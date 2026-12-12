# External Data Collection and News Intelligence

## What It Is For

The External Data Collection and News Intelligence feature lets outside clients read news-derived intelligence from the platform through defined interfaces. Clients can retrieve correlation and country-level intelligence results for use in their own tools and reporting. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) A core use case is retrieving country intelligence index scores for requested countries, but only after the request and the workspace scope have been validated. [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) Each request may name at most 31 countries, which keeps every call bounded. [news/schemas.py:262-262](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L262-L262) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231) Cross-domain intelligence correlations can be requested for a specific time window, a chosen set of sources, and selected regions, and the results are backed by evidence. [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) A correlation request must name between 1 and 32 regions. [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184) [timeline/_reads.py:373-373](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/timeline/_reads.py#L373-L373) Signal counts also carry a value limit, so a single request cannot ask for unbounded volume. [news/schemas.py:220-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L220-L220) An external client can obtain the workflow catalog for a workspace, but only after its identity, membership, and source inputs have been checked. [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) Clients can also look up whether the workflow tied to a given source is activated. [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) Managed connector configuration for a source is released only after its identifiers, authentication, and supported type are confirmed. [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) Clients can submit sample data for a workflow source, which allows the source to be assessed against real input. [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) Before a workflow is relied on, clients can validate a draft, and invalid input, identity, or revisions lead to rejection. [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) They can also confirm that a source's workflow definition is valid before it is used. [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) Provider bearer credentials must be sent in the authorization header, and requests that do not follow this are rejected. [_routes/config.py:409-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L409-L412) If an expected authentication method is specified, a request whose authentication method differs from it is rejected. [_routes/config.py:405-408](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L405-L408) Verified bot identifiers are capped at 20 characters. [_routes/common.py:316-316](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/common.py#L316-L316)

## Who Uses It

- External client
- owner_admin_viewer_role
- Timer

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|
| UC-WOR-06 | [Retrieve country intelligence index scores](fn-uc--UC-WOR-06) | command | External client [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| UC-WOR-07 | [Retrieve cross-domain intelligence correlations](fn-uc--UC-WOR-07) | command | External client [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) |
| UC-WOR-03 | [Retrieve the workflow catalog for a workspace](fn-uc--UC-WOR-03) | command | External client [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) |
| UC-WOR-02 | Report the activation state of a source's workflow | command | External client [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) |
| UC-WOR-04 | [Retrieve managed connector configuration for a workflow source](fn-uc--UC-WOR-04) | command | External client [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) |
| UC-WOR-01 | Submit REST sample for workflow source | command | External client [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) |
| UC-WOR-09 | [Validate a source workflow draft](fn-uc--UC-WOR-09) | command | External client [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| UC-WOR-05 | [Update workflow configuration for a source](fn-uc--UC-WOR-05) | command | OwnerWrite [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) |
| UC-WOR-08 | Validate a source's workflow definition | command | External client [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) |

### UC-WOR-02: Report the activation state of a source's workflow

#### Summary

- Id: UC-WOR-02 [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Goal: An external client can look up whether the workflow tied to a given source is activated. [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Actors: External client [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Trigger: GET /n8n/workflows/{source_id}/activation [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)
- Confidence: confirmed [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)

#### Main Flow

1. The external client sends a request to read the activation state of the workflow linked to the given source. [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)

#### Test Scenarios

- [Test Scenarios: External Data Collection and News Intelligence](fn-tests--cap-563ad85c) [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001)


> Coverage: the analysed code path for this use case is incomplete.


### UC-WOR-01: Submit REST sample for workflow source

#### Summary

- Id: UC-WOR-01 [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Goal: Allow an external client to submit a REST sample for a workflow source. [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Actors: External client [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Trigger: POST /n8n/workflows/{source_id}/rest-sample [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)
- Confidence: confirmed [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)

#### Main Flow

1. The external client submits a REST sample for the specified workflow source. [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)

#### Test Scenarios

- [Test Scenarios: External Data Collection and News Intelligence](fn-tests--cap-563ad85c) [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309)


> Coverage: the analysed code path for this use case is incomplete.


### UC-WOR-08: Validate a source's workflow definition

#### Summary

- Id: UC-WOR-08 [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Goal: An external client checks that a source's workflow definition is valid before it is used. [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Actors: External client [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Trigger: POST /n8n/workflows/{source_id}/validate [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)
- Confidence: confirmed [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)

#### Main Flow

1. The external client submits a validation request for the workflow attached to a given source. [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)

#### Test Scenarios

- [Test Scenarios: External Data Collection and News Intelligence](fn-tests--cap-563ad85c) [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964)


> Coverage: the analysed code path for this use case is incomplete.


## Rules

The business rules of this feature are listed in [Business Rules: External Data Collection and News Intelligence](fn-rules--cap-563ad85c) [news/routes.py:231-231](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L231-L231) [news/schemas.py:184-184](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/schemas.py#L184-L184).

## Open Questions

| Id | Question | Status |
|---|---|---|
| unk-capability_naming-9 | Which business capability do the labels of cap-563ad85c describe?  | open |

## Traceability

| Use case | Code |
|---|---|
| UC-WOR-06 | `read_cii_availability` [news/routes.py:227-228](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L227-L228) |
| UC-WOR-07 | `read_correlations` [news/routes.py:191-192](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/routes.py#L191-L192) |
| UC-WOR-03 | `get_catalog` [_routes/config.py:735-736](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L735-L736) |
| UC-WOR-02 | `get_activation` [_routes/config.py:1000-1001](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L1000-L1001) |
| UC-WOR-04 | `get_configuration` [_routes/config.py:70-71](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L70-L71) |
| UC-WOR-01 | `fetch_rest_sample` [_routes/config.py:304-309](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L304-L309) |
| UC-WOR-09 | `validate_draft_configuration` [_routes/config.py:139-144](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L139-L144) |
| UC-WOR-05 | `put_configuration` [_routes/config.py:864-865](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L864-L865) |
| UC-WOR-08 | `validate_configuration` [_routes/config.py:959-964](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provisioning/_routes/config.py#L959-L964) |
