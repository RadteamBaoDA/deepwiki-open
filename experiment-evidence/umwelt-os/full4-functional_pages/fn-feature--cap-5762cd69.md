# Workspace Knowledge Graph and Document Management

## What It Is For

The Workspace Knowledge Graph and Document Management feature keeps private documents, entities, and relationships together inside each workspace. PostgreSQL is the canonical source of truth for graph data, and access is fenced by workspace so that one workspace's information stays separate from another's. [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)

```mermaid
flowchart LR
  u1["Delete a relationship"]
  a1("User with workspace write access")
  u2["List workspace documents"]
  a2("User not determined")
  u3["GET /api/v1/documents/provider-snapshots"]
  a3("User with workspace observer read access")
  u4["POST /api/v1/documents/provider-snapsho…"]
  a4("User with workspace read access")
  u5["Create a relationship between two entit…"]
  u6["View / search Knowledge document list"]
  u7["View / search Text panel"]
  u8["View / search Map gadget"]
  u9["View / search Entity graph"]
  a1 --> u1
  a2 --> u2
  a3 --> u3
  a4 --> u4
  a1 --> u5
  a2 --> u6
  a3 --> u7
  a4 --> u8
  a4 --> u9
```

[relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)

## Who Uses It

- Signed-in user
- User with workspace read access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-REL-02 | Delete a relationship | The system checks that the request does not break this rule: Relationship not found. | DELETE /api/v1/relationships/{relationship_id} | below [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |
| UC-REL-03 | List workspace documents | A user retrieves the documents available to them in the workspace. | GET /api/v1/documents | below [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) |
| UC-REL-04 | GET /api/v1/documents/provider-snapshots |  | GET /api/v1/documents/provider-snapshots | below [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) |
| UC-REL-05 | POST /api/v1/documents/provider-snapshots | The system checks that the request does not break this rule: A valid workspace owner is required. | POST /api/v1/documents/provider-snapshots | below [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) |
| UC-REL-01 | Create a relationship between two entities | The system validates the request. | POST /api/v1/relationships | below [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |
| UC-REL-08 | Refresh document list |  | User (not determined) chooses "Refresh document list" on Knowledge document list | below [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) |
| UC-REL-09 | list gadget document projections |  | User with workspace observer read access starts "list gadget document projections" on Text panel | below [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) |
| UC-REL-07 | Load more evidence |  | User with workspace read access chooses "Load more evidence" on Map gadget | below [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) |
| UC-REL-06 | Load more relationships |  | User with workspace read access chooses "Load more relationships" on Entity graph | below [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) |

### UC-REL-02: Delete a relationship

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-02 | The system checks that the request does not break this rule: Relationship not found. | User with workspace write access | DELETE /api/v1/relationships/{relationship_id} | confirmed [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Delete a relationship
  s1->>s1: validates the request
  s1->>s1: checks relationship id
  s1-->>a1: result
  break rejected
  s1-->>a1: Relationship not found
  end
  break invalid reason
  s1-->>a1: reason cannot be blank Owner action rea…
  end
```

[relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)

#### Preconditions

- Requires workspace write. [relationships/routes.py:98-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L98-L98)

#### Main Flow

1. A user with workspace write access submits a request to delete a relationship. [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)
2. The system checks that the relationship identifier has the required format and that the reason is present and between 1 and 300 characters long. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100)
3. The system checks that the request does not break this rule: Relationship not found. [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Relationship not found" when public.remove_relationship returns a falsy result for the session, relationship_id, reason, scope, and the multi workspace enabled setting [relationships/routes.py:104-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L104-L111) | Relationship not found |  | [BR-REL-16](fn-rules--cap-5762cd69) |
| E2 | If Reason is invalid, the system shows "reason cannot be blank; Owner action reason must contain 1 to 300 characters". [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120) | reason cannot be blank; Owner action reason must contain 1 to 300 characters |  | [BR-AUT-36](fn-rules--cap-5fb87755), [BR-REL-04](fn-rules--cap-5762cd69) |


#### Business Rules

[BR-AUT-36](fn-rules--cap-5fb87755), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REL-04](fn-rules--cap-5762cd69), [BR-REL-06](fn-rules--cap-5762cd69), [BR-REL-16](fn-rules--cap-5762cd69) [timeline/schemas.py:339-344](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L339-L344) [knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [relationships/routes.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L94-L95)



### UC-REL-03: List workspace documents

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-03 | A user retrieves the documents available to them in the workspace. | User (not determined) | GET /api/v1/documents | confirmed [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216) |

#### Main Flow

1. The user requests the list of documents through the documents endpoint. [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [documents/routes.py:215-216](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L215-L216)


> Coverage: the analysed code path for this use case is incomplete.


### UC-REL-04: GET /api/v1/documents/provider-snapshots

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-04 | The system checks that the request does not break this rule: A valid workspace and positive revisions are required. | User with workspace observer read access | GET /api/v1/documents/provider-snapshots | inferred [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant s1 as System
  a1->>s1: GET /api/v1/documents/provider-snapshots
  s1->>s1: validates the request
  s1->>s1: checks actor user id
  s1->>s1: checks workspace owner user id
  s1-->>a1: result
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  break rejected
  s1-->>a1: A positive actor ID is required
  end
  Note over s1: 3 more exceptions: see table
```

[documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)

#### Preconditions

- Requires workspace observer read. [documents/routes.py:169-169](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L169-L169)

#### Main Flow

1. User with workspace observer read access calls GET /api/v1/documents/provider-snapshots. [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)
2. The system checks that the identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
4. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)
5. The system confirms that a valid workspace and positive revisions are required, rejecting a workspace ID that is not a UUID or any revision that is not a positive integer. [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E2 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E4 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E5 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E6 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E7 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [documents/routes.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L64-L65) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [documents/routes.py:165-166](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L165-L166)



### UC-REL-05: POST /api/v1/documents/provider-snapshots

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-05 | The system checks that the request does not break this rule: A valid workspace owner is required. | User with workspace read access | POST /api/v1/documents/provider-snapshots | inferred [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant s1 as System
  a1->>s1: POST /api/v1/documents/provider-snapsho…
  s1->>s1: validates the request
  s1->>s1: checks value
  s1->>s1: validates the request
  s1-->>a1: result
  break rejected
  s1-->>a1: version_ids must be unique
  end
  break rejected
  s1-->>a1: Instance operator identity is required
  end
  break rejected
  s1-->>a1: A valid workspace owner is required
  end
  break rejected
  s1-->>a1: A valid workspace and positive revision…
  end
  Note over s1: 4 more exceptions: see table
```

[documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)

#### Preconditions

- Requires workspace read. [documents/routes.py:148-148](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L148-L148)

#### Main Flow

1. User with workspace read access calls POST /api/v1/documents/provider-snapshots. [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)
2. The system checks that the submitted identifiers match the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: version_ids must be unique. [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683)
4. The system confirms that the version identifiers in the request are unique. [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683) [documents/schemas.py:676-676](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L676-L676)
5. The system checks that the request does not break this rule: Instance operator identity is required. [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56)
6. The system checks that the request does not break this rule: A valid workspace owner is required. [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "version_ids must be unique" when the list of version IDs contains repeated values [documents/schemas.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L682-L683) | version_ids must be unique |  | [BR-REL-15](fn-rules--cap-5762cd69) |
| E2 | Rejected with "Instance operator identity is required" when the acting user ID is not an integer or is not 1 for the instance operator role [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E3 | Rejected with "A valid workspace owner is required" when the workspace owner ID is not a whole number or is zero or negative [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E4 | Rejected with "A valid workspace and positive revisions are required" when the workspace ID is not a UUID, or the membership revision or the configuration revision is not a positive whole number [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E5 | Rejected with "A positive actor ID is required" when the actor ID is not a whole number or is zero or negative [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E6 | Rejected with "A valid workspace and membership role are required" when the workspace identifier is malformed or the membership role is neither owner nor member [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E7 | Rejected with "A positive membership revision is required" when the membership revision is not an integer or is zero or negative [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E8 | Rejected with "Workspace owner required" when the caller's role is neither owner nor admin viewer [documents/routes.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L64-L65) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-254](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REL-12](fn-rules--cap-5762cd69), [BR-REL-13](fn-rules--cap-5762cd69), [BR-REL-14](fn-rules--cap-5762cd69), [BR-REL-15](fn-rules--cap-5762cd69) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [documents/routes.py:143-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L143-L144)



### UC-REL-01: Create a relationship between two entities

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-01 | The system validates the request. | User with workspace write access | POST /api/v1/relationships | confirmed [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Create a relationship between two entit…
  s1->>s1: validates the request
  s1->>s1: validates the request
  s1-->>a1: result
  break invalid confidence
  s1-->>a1: score must be finite and between 0 and 1
  end
  break invalid reason
  s1-->>a1: reason cannot be blank Owner action rea…
  end
  break invalid type
  s1-->>a1: Source type does not match the register…
  end
```

[relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)

#### Preconditions

- Requires workspace write. [relationships/routes.py:68-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L68-L68)

#### Main Flow

1. A user with workspace write access submits a request to create a relationship between two entities. [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)
2. The system validates the relationship input, including the required ID formats, the type name rules, the confidence value limit, the evidence item limit, the reason length, and the source type match. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195) [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32)
3. The system checks that the request contains only the allowed relationship fields and rejects any unknown fields. [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32) [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If confidence is invalid, the system shows "score must be finite and between 0 and 1". [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310) | score must be finite and between 0 and 1 |  | [BR-AUT-03](fn-rules--cap-5fb87755) |
| E2 | If Reason is invalid, the system shows "reason cannot be blank; Owner action reason must contain 1 to 300 characters". [relationships/routes.py:100-100](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L100-L100) [knowledge/entity-detail-view.tsx:1120-1120](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail-view.tsx#L1120-L1120) | reason cannot be blank; Owner action reason must contain 1 to 300 characters |  | [BR-AUT-36](fn-rules--cap-5fb87755), [BR-REL-04](fn-rules--cap-5762cd69) |
| E3 | If Data Source type is invalid, the system shows "Source type does not match the registered provider". [sources/schemas.py:35-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/sources/schemas.py#L35-L36) [timeline/schemas.py:466-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L466-L473) | Source type does not match the registered provider |  | [BR-DAS2-06](fn-rules--cap-ac507a41) |


#### Business Rules

[BR-AUT-03](fn-rules--cap-5fb87755), [BR-AUT-36](fn-rules--cap-5fb87755), [BR-DAS2-06](fn-rules--cap-ac507a41), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1), [BR-REL-01](fn-rules--cap-5762cd69), [BR-REL-02](fn-rules--cap-5762cd69), [BR-REL-04](fn-rules--cap-5762cd69), [BR-REL-05](fn-rules--cap-5762cd69), [BR-REL-06](fn-rules--cap-5762cd69), [BR-REL-07](fn-rules--cap-5762cd69), [BR-REL-09](fn-rules--cap-5762cd69), [BR-REL-10](fn-rules--cap-5762cd69), [BR-REL-11](fn-rules--cap-5762cd69) [entities/_extraction.py:599-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_extraction.py#L599-L600) [timeline/schemas.py:310-310](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/schemas.py#L310-L310)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [relationships/routes.py:66-67](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L66-L67)



### UC-REL-08: Refresh document list

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-08 | not stated | User (not determined) | User (not determined) chooses "Refresh document list" on Knowledge document list | inferred [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Knowledge document list
  participant s1 as System
  participant x1 as GET /api/v1/documents
  a1->>u1: Refresh document list
  u1->>s1: Refresh document list
  s1->>x1: GET /api/v1/documents
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)

#### Main Flow

1. User (not determined) opens Knowledge document list and chooses "Refresh document list". [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
2. The system calls GET /api/v1/documents. [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [knowledge/api.ts:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L273-L273)



### UC-REL-09: list gadget document projections

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-09 | not stated | User with workspace observer read access | User with workspace observer read access starts "list gadget document projections" on Text panel | inferred [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Text panel
  participant s1 as System
  a1->>u1: list gadget document projections
  u1->>s1: list gadget document projections
  s1->>s1: checks
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1-->>u1: result
  break rejected
  s1-->>u1: Browser download limit exceeded
  end
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Instance operator identity is required
  end
  break rejected
  s1-->>u1: A valid workspace owner is required
  end
  Note over s1: 5 more exceptions: see table
```

[knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)

#### Preconditions

- Requires workspace observer read. [documents/routes.py:253-253](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L253-L253)

#### Main Flow

1. User with workspace observer read access starts "list gadget document projections" on Text panel. [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)
2. The system checks that the request does not break this rule: Browser download limit exceeded. [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system validates the request. [model_gateway/schemas.py:294-294](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/model_gateway/schemas.py#L294-L294)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the system shows "Browser download limit exceeded". [connectors/crawl.py:404-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L404-L405) | Browser download limit exceeded |  | [BR-GEN-3698](fn-rules--cap-gen) |
| E2 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E3 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E4 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "Workspace owner required". [documents/routes.py:64-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L64-L65) | Workspace owner required |  | [BR-GEN-3459](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-322](fn-rules--cap-gen), [BR-GEN-3459](fn-rules--cap-gen), [BR-GEN-3698](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-390](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-OTH-08](fn-rules--cap-d0941e68), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REL-03](fn-rules--cap-5762cd69), [BR-REL-08](fn-rules--cap-5762cd69) [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [knowledge/api.ts:321-321](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L321-L321)



### UC-REL-07: Load more evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-07 | not stated | User with workspace read access | User with workspace read access chooses "Load more evidence" on Map gadget | inferred [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Map gadget
  participant s1 as System
  a1->>u1: Load more evidence
  u1->>s1: Load more evidence
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks from at, to at
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Geospatial observation query is invalid
  end
```

[observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)

#### Preconditions

- Requires workspace read. [observations/routes.py:35-35](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/routes.py#L35-L35)

#### Main Flow

1. User with workspace read access opens Map gadget and chooses "Load more evidence". [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: invalid observation time window. [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106)
5. The system validates the request. [observations/schemas.py:65-65](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L65-L65) [observations/schemas.py:59-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L59-L59)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Geospatial observation query is invalid". [observations/schemas.py:103-106](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/schemas.py#L103-L106) [observations/routes.py:56-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/observations/routes.py#L56-L56) | 422: Geospatial observation query is invalid |  | [BR-GEN-3513](fn-rules--cap-gen) |


#### Business Rules

[BR-GEN-322](fn-rules--cap-gen), [BR-GEN-325](fn-rules--cap-gen), [BR-GEN-3513](fn-rules--cap-gen), [BR-GEN-593](fn-rules--cap-gen), [BR-GEN-594](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1), [BR-REL-08](fn-rules--cap-5762cd69) [chat/db_query.py:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/db_query.py#L142-L142) [news/schemas.py:20-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L20-L20)

#### Test Scenarios

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [observations/api.ts:85-85](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/observations/api.ts#L85-L85)



### UC-REL-06: Load more relationships

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REL-06 | not stated | User with workspace read access | User with workspace read access chooses "Load more relationships" on Entity graph | inferred [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Entity graph
  participant s1 as System
  a1->>u1: Load more relationships
  u1->>s1: Load more relationships
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)

#### Preconditions

- Requires workspace read. [relationships/routes.py:34-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L34-L34)

#### Main Flow

1. User with workspace read access opens Entity graph and chooses "Load more relationships". [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)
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

- [Test Scenarios: Workspace Knowledge Graph and Document Management](fn-tests--cap-5762cd69) [knowledge/api.ts:526-526](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L526-L526)



## Screens

| Screen | Route |
|---|---|
| Entity documents tab [detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413) | — |
| Entity graph [knowledge/entity-graph.tsx:527-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-graph.tsx#L527-L528) | — |
| Map gadget  | — |
| Knowledge document list [knowledge/document-list.tsx:20-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-list.tsx#L20-L55) | — |
| Text panel [gadgets/text-panel.tsx:30-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/text-panel.tsx#L30-L95) | — |
| Watchlist gadget screen [gadgets/watchlist-gadget.tsx:297-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/watchlist-gadget.tsx#L297-L370) | — |

### Entity graph

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Entity graph</span></div><div style="padding:12px"><div style="font-size:12px;opacity:.7">Use arrow keys to pan, plus and minus to zoom, and Home to refocus.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Relationship valid at (UTC date)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Knowledge recorded by (UTC date)</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box">yyyy-mm-dd</div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Pan left</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Pan right</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Pan up</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Pan down</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Zoom in</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Zoom out</span><span style="font-size:11px;opacity:.7">+6 more</span></div></div></div>

[knowledge/entity-graph.tsx:527-528](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-graph.tsx#L527-L528) [knowledge/entity-graph.tsx:308-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-graph.tsx#L308-L309)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Relationship valid at (UTC date) | date | — | — |
| Knowledge recorded by (UTC date) | date | — | — |
| Pan left | button | — | — |
| Pan right | button | — | — |
| Pan up | button | — | — |
| Pan down | button | — | — |
| Zoom in | button | — | — |
| Zoom out | button | — | — |
| Reset graph | button | — | — |
| Refocus graph | button | — | — |
| Load more graph neighbors | button | `disabled while isExpanding` | — |
| Retry | button | — | — |
| Load more relationships | button | `history.isFetchingNextPage` | — |
| Select relationship evidence | button | — | — |

### Knowledge document list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Knowledge document list</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Documents</div><div style="font-size:12px;opacity:.7">Your private library of documents and notes.</div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>Show data records</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh document list</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Upload file</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">New document</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more</span></div></div></div>

[knowledge/document-list.tsx:20-55](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-list.tsx#L20-L55) [knowledge/document-list.tsx:75-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/document-list.tsx#L75-L76)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Show data records | checkbox | — | — |
| Refresh document list | button | `!refreshingUpdates` | — |
| Upload file | button | — | — |
| New document | button | — | — |
| Retry | button | — | — |
| Load more | button | `!documents.isFetchingNextPage` | — |

### Entity documents tab

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Entity documents tab</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Aliases</div><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more relationships</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more events</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more evidence</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Back</span></div></div></div>

[detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413) [detail/entity-dialog-body.tsx:273-282](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L273-L282)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Retry | button | — | — |
| Load more relationships | button | — | — |
| Load more events | button | — | — |
| Load more evidence | button | — | — |
| Back | button | — | — |

### Map gadget

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Map gadget</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Evidence points ({count})</div><table style="width:100%;border-collapse:collapse"><tr><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th><th style="border-bottom:1px solid #8884;padding:4px"><div style="height:8px;background:#8883;width:70%"></div></th></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr><tr><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td><td style="padding:4px"><div style="height:8px;background:#8883;width:70%"></div></td></tr></table><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more evidence</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Open map</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Hide map</span></div></div></div>

[gadgets/map-gadget.tsx:217-224](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/map-gadget.tsx#L217-L224) [gadgets/map-gadget.tsx:330-332](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/map-gadget.tsx#L330-L332)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Load more evidence | button | `!observations.isFetchingNextPage` | — |
| Open map | button | — | — |
| Hide map | button | — | — |

## Rules

The business rules of this feature are listed in [Business Rules: Workspace Knowledge Graph and Document Management](fn-rules--cap-5762cd69): 16 validation [relationships/schemas.py:32-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L32-L32) [relationships/schemas.py:36-36](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/schemas.py#L36-L36).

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
