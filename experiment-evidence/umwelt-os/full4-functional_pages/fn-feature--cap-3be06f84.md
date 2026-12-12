# Knowledge Entity Management

## What It Is For

Knowledge Entity Management keeps track of the people, companies, and projects that the workspace extracts, so each one is represented as a single knowledge entity. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) Users can create a new entity, and the system checks that the request meets its conditions before accepting it. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)

```mermaid
flowchart LR
  u1["Delete a workspace entity"]
  a1("User with workspace write access")
  u2["GET /api/v1/entities/extractions/ docum…"]
  a2("External client")
  u3["Delete entity alias"]
  u4["Update entity"]
  u5["Create entity"]
  u6["Assign and confirm evidence"]
  a3("User not determined")
  u7["Resolve relationship review"]
  u8["Add entity alias"]
  u9["Preview merge entity"]
  u10["Preview split entity"]
  u11["Merge entity"]
  u12["Split an entity"]
  a1 --> u1
  a2 --> u2
  a1 --> u3
  a1 --> u4
  a1 --> u5
  a3 --> u6
  a3 --> u7
  a1 --> u8
  a3 --> u9
  a3 --> u10
  a1 --> u11
  a1 --> u12
```

[entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)

> 5 more use cases are listed in the table below.

## Who Uses It

- Signed-in user
- User with workspace write access

## Use Cases

| Id | Use case | Goal | Trigger | Page |
|---|---|---|---|---|
| UC-ENT-05 | Delete a workspace entity | The system checks a condition that the request must meet. | DELETE /api/v1/entities/{Entity} | below [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) |
| UC-ENT-06 | GET /api/v1/entities/extractions/{document_version_id} | The system checks that the request does not break this rule: Entity extraction status not found. | GET /api/v1/entities/extractions/{document_version_id} | below [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) |
| UC-ENT-04 | Delete entity alias | The system checks that the request does not break this rule: Alias not found. | User with workspace write access starts "Delete entity alias" on Entity detail | below [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) |
| UC-ENT-13 | Update entity | The system checks that the request does not break this rule: Entity not found. | User with workspace write access starts "Update entity" on Entity detail | below [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) |
| UC-ENT-03 | Create entity | The system checks a condition that the request must meet. | User with workspace write access chooses "Create entity" on Entity list | below [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) |
| UC-ENT-02 | Assign and confirm evidence |  | User (not determined) chooses "Assign and confirm evidence" on Entity review card | below [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) |
| UC-ENT-10 | Resolve relationship review | The system verifies response. | User (not determined) chooses "Resolve from exact endpoint evidence" on Entity review card | below [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) |
| UC-ENT-01 | Add entity alias |  | User with workspace write access starts "Add entity alias" on Entity detail | below [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) |
| UC-ENT-08 | Preview merge entity | Let a user preview the effect of merging one entity into another before the correction is applied. | User (not determined) starts "Preview merge entity" on Entity detail | below [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) |
| UC-ENT-09 | Preview split entity | The system validates the request. | User (not determined) starts "Preview split entity" on Entity detail | below [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) |
| UC-ENT-07 | Merge entity |  | User with workspace write access starts "Merge entity" on Entity detail | below [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) |
| UC-ENT-11 | Split an entity |  | User with workspace write access starts "Split an entity" on Entity detail | below [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) |
| UC-ENT-12 | Suppress entity evidence | Remove chosen evidence memberships from an entity so that they no longer support it. | User with workspace write access starts "Suppress entity evidence" on Entity detail | below [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710) |
| UC-ENT-16 | Refresh entities |  | User with workspace observer read access chooses "Refresh entities" on Entity gadget | below [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) |
| UC-ENT-17 | Load more review candidates |  | User with workspace observer read access chooses "Load more review candidates" on Entity list | below [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) |
| UC-ENT-14 | Review the canonical entity |  | User with workspace observer read and workspace read access chooses "Review the canonical entity" on Entity documents tab | below [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) |
| UC-ENT-15 | Review the canonical entity |  | User with workspace read access chooses "Review the canonical entity" on Entity detail | below [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) |

### UC-ENT-05: Delete a workspace entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-05 | The system checks a condition that the request must meet. | User with workspace write access | DELETE /api/v1/entities/{Entity} | inferred [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant s1 as System
  a1->>s1: Delete a workspace entity
  s1->>s1: validates the request
  s1->>s1: checks entity id
  s1->>s1: checks
  s1-->>a1: result
  break rejected
  s1-->>a1: Entity not found
  end
  break http exception
  s1-->>a1: http exception
  end
```

[entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)

#### Preconditions

- Requires workspace write. [entities/routes.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L491-L491)

#### Main Flow

1. A user with workspace write access submits a request to delete an entity by its identifier. [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)
2. The system checks that the entity identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503)
4. The system checks a condition that the request must meet. [entities/routes.py:507-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L507-L508)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Entity not found" when the entity deletion does not succeed for the given entity [entities/routes.py:496-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L496-L503) | Entity not found |  | [BR-ENT-33](fn-rules--cap-3be06f84) |
| E2 | Rejected when the correction conflict reports the state "entity_missing" [entities/routes.py:507-508](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L507-L508) | http exception |  | [BR-ENT-29](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-29](fn-rules--cap-3be06f84), [BR-ENT-33](fn-rules--cap-3be06f84), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [entities/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L365-L366) [entities/routes.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L402-L403)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [entities/routes.py:486-487](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L486-L487)



### UC-ENT-06: GET /api/v1/entities/extractions/{document_version_id}

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-06 | The system checks that the request does not break this rule: Entity extraction status not found. | External client | GET /api/v1/entities/extractions/{document_version_id} | inferred [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53) |

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  a1->>s1: GET /api/v1/entities/extractions/ docum…
  s1->>s1: validates the request
  s1->>s1: checks
  s1-->>a1: result
  break rejected
  s1-->>a1: Entity extraction status not found
  end
```

[entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)

#### Main Flow

1. External client calls GET /api/v1/entities/extractions/{document_version_id}. [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)
2. The system checks that the document version identifier matches the required format. [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)
3. The system checks that the request does not break this rule: Entity extraction status not found. [entities/routes.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L67-L68)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Entity extraction status not found" when no entity extraction status is found for the requested document version [entities/routes.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L67-L68) | Entity extraction status not found |  | [BR-ENT-34](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-34](fn-rules--cap-3be06f84), [BR-GEN-254](fn-rules--cap-gen), [BR-GEN-4377](fn-rules--cap-gen), [BR-GEN-4393](fn-rules--cap-gen), [BR-GEN-4397](fn-rules--cap-gen), [BR-OWN-11](fn-rules--cap-9056fbe1) [entities/routes.py:67-68](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L67-L68) [service/schemas.py:195-195](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/service/schemas.py#L195-L195)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [entities/routes.py:51-53](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L51-L53)



### UC-ENT-04: Delete entity alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-04 | The system checks that the request does not break this rule: Alias not found. | User with workspace write access | User with workspace write access starts "Delete entity alias" on Entity detail | inferred [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Delete entity alias
  u1->>s1: Delete entity alias
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Alias not found
  end
```

[knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)

#### Preconditions

- Requires workspace write. [entities/routes.py:243-243](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L243-L243)

#### Main Flow

1. The user with workspace write access starts deleting an alias from the Entity detail screen. [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Alias not found. [entities/routes.py:248-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L248-L256)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Alias not found" when public.delete_alias returns a falsy result for the session, Entity, alias_id, reason, scope, and the multi workspace enabled setting [entities/routes.py:248-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L248-L256) | Alias not found |  | [BR-ENT-30](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-30](fn-rules--cap-3be06f84), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/routes.py:248-256](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L248-L256) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:423-423](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L423-L423)



### UC-ENT-13: Update entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-13 | The system checks that the request does not break this rule: Entity not found. | User with workspace write access | User with workspace write access starts "Update entity" on Entity detail | inferred [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Update entity
  u1->>s1: Update entity
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Entity not found
  end
```

[knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)

#### Preconditions

- Requires workspace write. [entities/routes.py:464-464](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L464-L464)

#### Main Flow

1. A user with workspace write access starts updating an entity from the entity detail screen. [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84)
5. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Entity not found" when the entity is not found [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482) | Entity not found |  | [BR-ENT-28](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-12](fn-rules--cap-3be06f84), [BR-ENT-28](fn-rules--cap-3be06f84), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/schemas.py:84-84](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L84-L84) [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:628-629](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L628-L629)



### UC-ENT-03: Create entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-03 | The system checks a condition that the request must meet. | User with workspace write access | User with workspace write access chooses "Create entity" on Entity list | inferred [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Entity list
  participant s1 as System
  a1->>u1: Create entity
  u1->>s1: Create entity
  s1->>s1: checks is stale
  s1->>s1: checks value
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: name cannot be blank
  end
```

[knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)

#### Preconditions

- Requires workspace write. [entities/routes.py:167-167](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L167-L167)

#### Main Flow

1. The user with workspace write access chooses Create entity on the Entity list screen. [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system collapses extra whitespace in the name and rejects the entity when the name is blank. [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59)
4. The system validates the entity fields, including type, name, description, metadata, aliases, and audit reason. [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48)
5. The system checks a condition that the request must meet. [entities/routes.py:172-178](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L172-L178)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "name cannot be blank" when the name is blank after whitespace is collapsed [entities/schemas.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L58-L59) | name cannot be blank |  | [BR-ENT-31](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-01](fn-rules--cap-3be06f84), [BR-ENT-02](fn-rules--cap-3be06f84), [BR-ENT-17](fn-rules--cap-3be06f84), [BR-ENT-18](fn-rules--cap-3be06f84), [BR-ENT-31](fn-rules--cap-3be06f84), [BR-GEN-3959](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:407-407](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L407-L407)



### UC-ENT-02: Assign and confirm evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-02 | A user assigns evidence to an entity from the review card and confirms the assignment against the current workspace state. | User (not determined) | User (not determined) chooses "Assign and confirm evidence" on Entity review card | inferred [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Entity review card
  participant s1 as System
  a1->>u1: Assign and confirm evidence
  u1->>s1: Assign and confirm evidence
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)

#### Main Flow

1. The user chooses to assign and confirm evidence from the entity review card. [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system validates the request. [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406) [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405)
4. The system checks a condition that the request must meet. [entities/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L127-L128)
5. The system checks a condition that the request must meet. [entities/routes.py:129-130](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L129-L130)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-ENT-10](fn-rules--cap-3be06f84), [BR-ENT-15](fn-rules--cap-3be06f84), [BR-ENT-16](fn-rules--cap-3be06f84), [BR-ENT-20](fn-rules--cap-3be06f84), [BR-ENT-24](fn-rules--cap-3be06f84), [BR-ENT-27](fn-rules--cap-3be06f84), [BR-GEN-3959](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/schemas.py:406-406](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L406-L406) [entities/schemas.py:405-405](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L405-L405)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:600-600](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L600-L600)



### UC-ENT-10: Resolve relationship review

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-10 | The system verifies response. | User (not determined) | User (not determined) chooses "Resolve from exact endpoint evidence" on Entity review card | inferred [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Entity review card
  participant s1 as System
  participant x1 as POST /api/v1/entities/review/$ candidat…
  a1->>u1: Resolve from exact endpoint evidence
  u1->>s1: Resolve relationship review
  s1->>x1: POST /api/v1/entities/review/$ candidat…
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Main Flow

1. The User chooses Resolve from exact endpoint evidence on the Entity review card. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
2. The system submits the relationship resolution request for the selected review candidate. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)
3. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
4. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
5. The system rejects the result when the response indicates a failure and reports the error to the User. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Postconditions

- The system submits the relationship resolution request for the selected review candidate. [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)

#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:616-616](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L616-L616)



### UC-ENT-01: Add entity alias

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-01 | Attach an alternative name to an existing entity so it can be recognized under that name in the workspace. | User with workspace write access | User with workspace write access starts "Add entity alias" on Entity detail | inferred [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Add entity alias
  u1->>s1: Add entity alias
  s1->>s1: checks is stale
  s1->>s1: checks
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Entity not found
  end
```

[knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)

#### Preconditions

- Requires workspace write. [entities/routes.py:210-210](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L210-L210)

#### Main Flow

1. A user with workspace write access starts adding an alias from the Entity detail screen. [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system checks a condition that the request must meet. [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231)
4. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L232-L233)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected with "Entity not found" when no entity is found for the requested entity ID [entities/routes.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L232-L233) | Entity not found |  | [BR-ENT-35](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-35](fn-rules--cap-3be06f84), [BR-GEN-3959](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/routes.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L232-L233) [temporal/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L127-L128)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:415-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L415-L415)



### UC-ENT-08: Preview merge entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-08 | Let a user preview the effect of merging one entity into another before the correction is applied. | User (not determined) | User (not determined) starts "Preview merge entity" on Entity detail | inferred [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Preview merge entity
  u1->>s1: Preview merge entity
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)

#### Main Flow

1. A user starts the preview merge entity action from the Entity detail screen. [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system rejects the response when it is not successful and reports the failure from its body. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system submits the merge request, which validates the merge target and both entity revisions before correction. [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-ENT-09](fn-rules--cap-3be06f84), [BR-ENT-11](fn-rules--cap-3be06f84), [BR-ENT-19](fn-rules--cap-3be06f84), [BR-ENT-23](fn-rules--cap-3be06f84), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:639-640](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L639-L640)



### UC-ENT-09: Preview split entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-09 | The system validates the request. | User (not determined) | User (not determined) starts "Preview split entity" on Entity detail | inferred [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663) |

```mermaid
sequenceDiagram
  participant a1 as User not determined
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Preview split entity
  u1->>s1: Preview split entity
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)

#### Main Flow

1. A user (role not determined) starts the preview split entity action from the Entity detail screen. [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)
2. The system checks whether the workspace has changed since the request began and rejects the request if it has. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. After reading the reply, the system checks again whether the workspace has changed and rejects the request if it has. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system rejects the request if the reply reports a failure and passes the failure back to the user. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)
5. The system checks that the evidence memberships to move are unique and rejects the request with "Evidence membership IDs must be unique" if any repeat. [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-ENT-03](fn-rules--cap-3be06f84), [BR-ENT-05](fn-rules--cap-3be06f84), [BR-ENT-07](fn-rules--cap-3be06f84), [BR-ENT-13](fn-rules--cap-3be06f84), [BR-ENT-21](fn-rules--cap-3be06f84), [BR-ENT-25](fn-rules--cap-3be06f84), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473) [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:662-663](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L662-L663)



### UC-ENT-07: Merge entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-07 | Combine a duplicate entity into a target entity in the workspace so that knowledge stays accurate and consistent. | User with workspace write access | User with workspace write access starts "Merge entity" on Entity detail | inferred [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Merge entity
  u1->>s1: Merge entity
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break http exception
  s1-->>u1: http exception
  end
```

[knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)

#### Preconditions

- Requires workspace write. [entities/routes.py:353-353](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L353-L353)

#### Main Flow

1. A user with workspace write access starts the merge entity action from the Entity detail screen. [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the merge target and both entity revisions before applying the correction. [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)
5. If the correction conflicts because the entity is reported as missing, the system rejects the merge. [entities/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L365-L366)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected when the correction conflict reports the state "entity_missing" [entities/routes.py:365-366](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L365-L366) | http exception |  | [BR-ENT-29](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-09](fn-rules--cap-3be06f84), [BR-ENT-11](fn-rules--cap-3be06f84), [BR-ENT-19](fn-rules--cap-3be06f84), [BR-ENT-23](fn-rules--cap-3be06f84), [BR-ENT-29](fn-rules--cap-3be06f84), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/schemas.py:453-453](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L453-L453) [entities/schemas.py:452-452](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L452-L452)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:674-675](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L674-L675)



### UC-ENT-11: Split an entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-11 | Move selected evidence memberships from an entity into a new entity while keeping the workspace data consistent. | User with workspace write access | User with workspace write access starts "Split an entity" on Entity detail | inferred [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Split an entity
  u1->>s1: Split an entity
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: validates the request
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break http exception
  s1-->>u1: http exception
  end
```

[knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)

#### Preconditions

- Requires workspace write. [entities/routes.py:390-390](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L390-L390)

#### Main Flow

1. A user with workspace write access starts the split entity action from the Entity detail screen. [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system validates the request. [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473)
5. The system checks a condition that the request must meet. [entities/routes.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L402-L403)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the workspace the request was made in is no longer current [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | Rejected when the correction conflict reports the state "entity_missing" [entities/routes.py:402-403](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L402-L403) | http exception |  | [BR-ENT-29](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-03](fn-rules--cap-3be06f84), [BR-ENT-05](fn-rules--cap-3be06f84), [BR-ENT-07](fn-rules--cap-3be06f84), [BR-ENT-13](fn-rules--cap-3be06f84), [BR-ENT-21](fn-rules--cap-3be06f84), [BR-ENT-25](fn-rules--cap-3be06f84), [BR-ENT-29](fn-rules--cap-3be06f84), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/schemas.py:473-473](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L473-L473) [entities/schemas.py:462-462](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L462-L462)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:698-699](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L698-L699)



### UC-ENT-12: Suppress entity evidence

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-12 | Remove chosen evidence memberships from an entity so that they no longer support it. | User with workspace write access | User with workspace write access starts "Suppress entity evidence" on Entity detail | inferred [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace write access
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Suppress entity evidence
  u1->>s1: Suppress entity evidence
  s1->>s1: validates the request
  s1->>s1: checks
  s1-->>u1: result
  break http exception
  s1-->>u1: http exception
  end
```

[knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)

#### Preconditions

- Requires workspace write. [entities/routes.py:427-427](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L427-L427)

#### Main Flow

1. A user with workspace write access starts suppressing entity evidence from the Entity detail screen. [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)
2. The system checks that each evidence membership ID in the request is unique so that each suppression applies only once. [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481) [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491)
3. The system checks a condition that the request must meet. [entities/routes.py:439-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L439-L440)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected when the correction conflict reports the state "entity_missing" [entities/routes.py:439-440](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L439-L440) | http exception |  | [BR-ENT-29](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-04](fn-rules--cap-3be06f84), [BR-ENT-06](fn-rules--cap-3be06f84), [BR-ENT-08](fn-rules--cap-3be06f84), [BR-ENT-14](fn-rules--cap-3be06f84), [BR-ENT-22](fn-rules--cap-3be06f84), [BR-ENT-26](fn-rules--cap-3be06f84), [BR-ENT-29](fn-rules--cap-3be06f84) [entities/schemas.py:491-491](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L491-L491) [entities/schemas.py:481-481](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L481-L481)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:710-710](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L710-L710)



### UC-ENT-16: Refresh entities

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-16 | not stated | User with workspace observer read access | User with workspace observer read access chooses "Refresh entities" on Entity gadget | inferred [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Entity gadget
  participant s1 as System
  a1->>u1: Refresh entities
  u1->>s1: Refresh entities
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks response
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)

#### Preconditions

- Requires workspace observer read. [entities/routes.py:76-76](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L76-L76)

#### Main Flow

1. User with workspace observer read access opens Entity gadget and chooses "Refresh entities". [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system verifies response. [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [core/api.ts:249-252](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L249-L252) [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:396-396](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L396-L396)



### UC-ENT-17: Load more review candidates

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-17 | not stated | User with workspace observer read access | User with workspace observer read access chooses "Load more review candidates" on Entity list | inferred [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read access
  participant u1 as UI Entity list
  participant s1 as System
  a1->>u1: Load more review candidates
  u1->>s1: Load more review candidates
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
```

[knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)

#### Preconditions

- Requires workspace observer read. [entities/routes.py:94-94](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L94-L94)

#### Main Flow

1. User with workspace observer read access opens Entity list and chooses "Load more review candidates". [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks a condition that the request must meet. [entities/routes.py:103-105](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L103-L105)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |


#### Business Rules

[BR-GEN-3959](fn-rules--cap-gen), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/routes.py:228-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L228-L231) [connectors/crawl.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/crawl.py#L792-L792)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:583-583](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L583-L583)



### UC-ENT-14: Review the canonical entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-14 | not stated | User with workspace observer read and workspace read access | User with workspace observer read and workspace read access chooses "Review the canonical entity" on Entity documents tab | inferred [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace observer read and w…
  participant u1 as UI Entity documents tab
  participant s1 as System
  a1->>u1: Review the canonical entity
  u1->>s1: Review the canonical entity
  s1->>s1: checks entity
  s1->>s1: checks page
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Entity not found
  end
  break rejected
  s1-->>u1: Status batch exceeds100 versions
  end
  break rejected
  s1-->>u1: A valid workspace ID is required
  end
  Note over s1: 10 more exceptions: see table
```

[knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)

#### Preconditions

- Requires workspace observer read, workspace read. [entities/routes.py:186-186](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L186-L186) [entities/routes.py:271-271](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L271-L271)

#### Main Flow

1. User with workspace observer read and workspace read access opens Entity documents tab and chooses "['Load more evidence', 'Review the canonical entity']". [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)
2. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280)
3. The system checks that the request does not break this rule: Entity not found. [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303)
4. The system checks a condition that the request must meet. [entities/routes.py:199-200](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L199-L200)
5. The system validates the request. [temporal/models.py:97-97](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L97-L97) [temporal/models.py:117-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/models.py#L117-L117)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Entity not found". [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280) | Entity not found |  | [BR-ENT-28](fn-rules--cap-3be06f84) |
| E3 | If the condition is not met, the system shows "Entity not found". [entities/routes.py:302-303](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L302-L303) | Entity not found |  | [BR-ENT-32](fn-rules--cap-3be06f84) |
| E4 | If the condition is not met, the system shows "Status batch exceeds100 versions". [temporal/public.py:592-593](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/public.py#L592-L593)  | 422: Status batch exceeds100 versions |  | [BR-GEN-2121](fn-rules--cap-gen) |
| E5 | If the condition is not met, the system shows "A valid workspace ID is required". [workspaces/schemas.py:114-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L114-L115) | A valid workspace ID is required |  | [BR-GEN-2712](fn-rules--cap-gen) |
| E6 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:125-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L125-L128) | A valid workspace owner is required |  | [BR-GEN-3556](fn-rules--cap-gen) |
| E7 | If the condition is not met, the system shows "Instance operator identity is required". [workspaces/schemas.py:55-56](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L55-L56) | Instance operator identity is required |  | [BR-GEN-3822](fn-rules--cap-gen) |
| E8 | If the condition is not met, the system shows "A valid workspace owner is required". [workspaces/schemas.py:57-58](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L57-L58) | A valid workspace owner is required |  | [BR-GEN-3826](fn-rules--cap-gen) |
| E9 | If the condition is not met, the system shows "A valid workspace and positive revisions are required". [workspaces/schemas.py:59-63](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L59-L63) | A valid workspace and positive revisions are required |  | [BR-GEN-2710](fn-rules--cap-gen) |
| E10 | If the condition is not met, the system shows "A positive actor ID is required". [workspaces/schemas.py:29-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L29-L30) | A positive actor ID is required |  | [BR-GEN-3825](fn-rules--cap-gen) |
| E11 | If the condition is not met, the system shows "A valid workspace and membership role are required". [workspaces/schemas.py:31-32](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L31-L32) | A valid workspace and membership role are required |  | [BR-GEN-2711](fn-rules--cap-gen) |
| E12 | If the condition is not met, the system shows "A positive membership revision is required". [workspaces/schemas.py:33-34](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L33-L34) | A positive membership revision is required |  | [BR-GEN-3824](fn-rules--cap-gen) |
| E13 | If the condition is not met, the system shows "Workspace owner required". [workspaces/admission.py:94-95](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/admission.py#L94-L95) | Workspace owner required |  | [BR-GEN-3028](fn-rules--cap-gen) |
| E14 | If the condition is not met, the system shows "Relationship not found". [relationships/routes.py:144-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/relationships/routes.py#L144-L145) | Relationship not found |  | [BR-ENT-36](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-28](fn-rules--cap-3be06f84), [BR-ENT-32](fn-rules--cap-3be06f84), [BR-ENT-36](fn-rules--cap-3be06f84), [BR-GEN-2121](fn-rules--cap-gen), [BR-GEN-2710](fn-rules--cap-gen), [BR-GEN-2711](fn-rules--cap-gen), [BR-GEN-2712](fn-rules--cap-gen), [BR-GEN-3028](fn-rules--cap-gen), [BR-GEN-321](fn-rules--cap-gen), [BR-GEN-3556](fn-rules--cap-gen), [BR-GEN-3822](fn-rules--cap-gen), [BR-GEN-3824](fn-rules--cap-gen), [BR-GEN-3825](fn-rules--cap-gen), [BR-GEN-3826](fn-rules--cap-gen), [BR-GEN-3959](fn-rules--cap-gen), [BR-GEN-4391](fn-rules--cap-gen), [BR-GEN-4394](fn-rules--cap-gen), [BR-GOA-07](fn-rules--cap-3f0d8680), [BR-GOA-23](fn-rules--cap-3f0d8680), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/routes.py:279-280](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L279-L280) [entities/routes.py:481-482](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L481-L482)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:400-400](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L400-L400) [knowledge/api.ts:432-432](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L432-L432)



### UC-ENT-15: Review the canonical entity

> Confidence note: part of this flow was inferred from code, not confirmed.

#### Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-ENT-15 | not stated | User with workspace read access | User with workspace read access chooses "Review the canonical entity" on Entity detail | inferred [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439) |

```mermaid
sequenceDiagram
  participant a1 as User with workspace read access
  participant u1 as UI Entity detail
  participant s1 as System
  a1->>u1: Review the canonical entity
  u1->>s1: Review the canonical entity
  s1->>s1: checks is stale
  s1->>s1: checks is stale
  s1->>s1: checks
  s1-->>u1: result
  break stale workspace error
  s1-->>u1: stale workspace error
  end
  break rejected
  s1-->>u1: Entity not found
  end
```

[knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)

#### Preconditions

- Requires workspace read. [temporal/routes.py:111-111](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L111-L111)

#### Main Flow

1. User with workspace read access opens Entity detail and chooses "Review the canonical entity". [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)
2. The system verifies is stale. [core/api.ts:244-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L244-L244)
3. The system verifies is stale. [core/api.ts:248-248](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L248-L248)
4. The system checks that the request does not break this rule: Entity not found. [temporal/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L127-L128)

#### Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | If the condition is not met, the request is rejected (stale workspace error). [core/api.ts:142-142](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/core/api.ts#L142-L142) | stale workspace error |  | [BR-OWN-70](fn-rules--cap-9056fbe1) |
| E2 | If the condition is not met, the system shows "Entity not found". [temporal/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L127-L128) | Entity not found |  | [BR-ENT-35](fn-rules--cap-3be06f84) |


#### Business Rules

[BR-ENT-35](fn-rules--cap-3be06f84), [BR-OWN-116](fn-rules--cap-9056fbe1), [BR-OWN-70](fn-rules--cap-9056fbe1) [entities/routes.py:232-233](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/routes.py#L232-L233) [temporal/routes.py:127-128](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/temporal/routes.py#L127-L128)

#### Test Scenarios

- [Test Scenarios: Knowledge Entity Management](fn-tests--cap-3be06f84) [knowledge/api.ts:439-439](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/api.ts#L439-L439)



## Screens

| Screen | Route |
|---|---|
| Entity documents tab [detail/entity-dialog-body.tsx:363-413](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/detail/entity-dialog-body.tsx#L363-L413) | — |
| Entity review card  | — |
| Entity detail [knowledge/entity-detail.tsx:10-41](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-detail.tsx#L10-L41) | — |
| Entity gadget [gadgets/entity-gadget.tsx:62-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/entity-gadget.tsx#L62-L145) | — |
| Entity list [knowledge/entity-list.tsx:45-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L45-L62) | — |

### Entity list

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Entity list</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">Entities</div><div style="font-weight:700;margin:4px 0">Review candidates</div><div style="font-size:12px;opacity:.7">Browse entities, source evidence, and identity corrections.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Type</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box;display:flex;justify-content:space-between"><span></span><span>▾</span></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Name *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Name must be between 1 and 300 characters long</div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Reason</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Filter entities</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Create entity</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Save entity</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more review candidates</span></div></div></div>

[knowledge/entity-list.tsx:45-62](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L45-L62) [knowledge/entity-list.tsx:77-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-list.tsx#L77-L92)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Type | select | — | — |
| Name * | text | BR-ENT-17 | — |
| Reason | text | — | — |
| Filter entities | text | — | — |
| Create entity | button (primary) | — | UC-ENT-03 |
| Save entity | button | — | — |
| Retry | button | — | — |
| Load more | button | `disabled when entities.isFetchingNextPage` | — |
| Load more review candidates | button | `disabled when review.isFetchingNextPage` | — |

### Entity review card

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Entity review card</span></div><div style="padding:12px"><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Reason *</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div><div style="font-size:11px;opacity:.7">Entity review assignment reason must be between 1 and 300 characters long</div></div><div style="margin:8px 0"><div><span style="display:inline-block;width:14px;height:14px;box-sizing:border-box;border:1px solid #8888;vertical-align:middle;margin-right:6px;border-radius:2px"></span><span>I confirm assigning this evidence to the selected entity</span></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0;border:2px solid currentColor;font-weight:700">Assign and confirm evidence</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Retry</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Load more</span><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Resolve from exact endpoint evidence</span></div></div></div>

[knowledge/entity-review-card.tsx:281-281](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L281-L281) [knowledge/entity-review-card.tsx:287-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/knowledge/entity-review-card.tsx#L287-L287)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Reason * | text | BR-ENT-20 | — |
| I confirm assigning this evidence to the selected entity | checkbox | — | — |
| Assign and confirm evidence | button (primary) | `!selected \|\| !confirmed \|\| assigned.isPending` | UC-ENT-02 |
| Retry | button | — | — |
| Load more | button | `!targets.isFetchingNextPage` | — |
| Resolve from exact endpoint evidence | button | `!confirmed \|\| resolved.isPending` | UC-ENT-10 |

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

### Entity gadget

<div style="max-width:560px;border:1px solid #8884;background:#8881;color:inherit;font-family:system-ui,sans-serif;font-size:14px"><div style="display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid #8884;font-weight:600"><span>Entity gadget</span></div><div style="padding:12px"><div style="font-weight:700;margin:4px 0">No entities found</div><div style="font-size:12px;opacity:.7">Extracted people, companies, and projects will be spotlit here as documents are ingested.</div><div style="margin:8px 0"><div style="font-size:12px;margin-bottom:2px">Filter entities...</div><div style="border:1px solid #8888;border-radius:3px;padding:2px 6px;opacity:.7;height:24px;width:100%;box-sizing:border-box"></div></div><div style="margin-top:12px"><span style="display:inline-block;border:1px solid #8888;border-radius:3px;padding:4px 10px;margin:0 6px 6px 0">Refresh entities</span></div></div></div>

[gadgets/entity-gadget.tsx:62-145](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/entity-gadget.tsx#L62-L145) [gadgets/entity-gadget.tsx:95-101](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/gadgets/entity-gadget.tsx#L95-L101)

| Element | Type | Rule or condition | Use case |
|---|---|---|---|
| Filter entities... | text | — | — |
| Refresh entities | button | `!entitiesQuery.isFetching` | — |

## Rules

The business rules of this feature are listed in [Business Rules: Knowledge Entity Management](fn-rules--cap-3be06f84): 36 validation [entities/schemas.py:50-50](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L50-L50) [entities/schemas.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/schemas.py#L48-L48).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-4 | Which business capability do the labels of cap-3be06f84 describe?  | open |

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
