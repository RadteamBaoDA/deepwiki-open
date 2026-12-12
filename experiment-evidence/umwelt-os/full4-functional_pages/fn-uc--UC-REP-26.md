# UC-REP-26: Record operator review of provider terms

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

| Id | Goal | Actor | Trigger | Confidence |
|---|---|---|---|---|
| UC-REP-26 | The system updates ConnectorProviderTerms. | External client | PUT /api/v1/connectors/sources/{workspace_id}/{source_id}/terms-review | inferred [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |

- Side effects (conditional): ConnectorSchedule [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)

```mermaid
sequenceDiagram
  participant a1 as External client
  participant s1 as System
  participant d1 as Data ConnectorProviderTerms
  participant d2 as Data ConnectorSchedule
  a1->>s1: Record operator review of provider terms
  s1->>s1: validates the request
  s1->>s1: checks operator
  s1->>s1: checks row, spec
  s1->>d1: updates
  opt may update ConnectorSchedule
  s1->>d2: updates
  end
  s1-->>a1: result
  break rejected
  s1-->>a1: Instance operator required
  end
  break rejected
  s1-->>a1: Provider terms not found
  end
  break rejected
  s1-->>a1: Review does not match the acknowledged…
  end
  break rejected
  s1-->>a1: Approval requires the allowed use
  end
```

[connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)

## Main Flow

1. An external client submits a request to record a review of a provider's terms for a connector source. [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
2. The system checks that the review request is well formed and contains no unexpected fields. [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48) [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49)
3. The system checks that the request does not break this rule: Instance operator required. [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857)
4. The system checks that the request does not break this rule: Provider terms not found. [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274)
5. The system checks that the request does not break this rule: Review does not match the acknowledged terms version. [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276)
6. The system saves the operator's review decision, reviewer, review time, allowed use, and evidence reference on the provider terms. [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287)
7. The system may update the connector schedule to reflect the review outcome. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)

## Alternative and Exception Flows

| # | When | Result | Shown to the user | Rule |
|---|---|---|---|---|
| E1 | Rejected with "Instance operator required" when the caller is not an instance operator [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857) | Instance operator required |  | [BR-REP-115](fn-rules--cap-323e93ee) |
| E2 | Rejected with "Provider terms not found" when the provider terms row is missing or the provider specification is missing [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274) | Provider terms not found |  | [BR-REP-233](fn-rules--cap-323e93ee) |
| E3 | Rejected with "Review does not match the acknowledged terms version" when the reviewed terms version does not match the stored terms version [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276) | Review does not match the acknowledged terms version |  | [BR-REP-66](fn-rules--cap-323e93ee) |
| E4 | Rejected with "Approval requires the allowed use" when the review state is "approved" and no allowed use is given [connectors/provider_terms.py:277-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L277-L278) | Approval requires the allowed use |  | [BR-REP-294](fn-rules--cap-323e93ee) |


## Postconditions

- The system saves the operator's review decision, reviewer, review time, allowed use, and evidence reference on the provider terms. [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287)
- The system may update the connector schedule to reflect the review outcome. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)

## Business Rules

[BR-GEN-2317](fn-rules--cap-gen), [BR-GEN-3330](fn-rules--cap-gen), [BR-REP-115](fn-rules--cap-323e93ee), [BR-REP-12](fn-rules--cap-323e93ee), [BR-REP-233](fn-rules--cap-323e93ee), [BR-REP-251](fn-rules--cap-323e93ee), [BR-REP-29](fn-rules--cap-323e93ee), [BR-REP-294](fn-rules--cap-323e93ee), [BR-REP-30](fn-rules--cap-323e93ee), [BR-REP-66](fn-rules--cap-323e93ee) [connectors/provider_eligibility.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L58-L59) [connectors/provider_eligibility.py:63-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L63-L70)

## Test Scenarios

- [Test Scenarios: External data source connectors and ingestion](fn-tests--cap-323e93ee) [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)

## Traceability

| Item | Code |
|---|---|
| S1 | `review_provider_terms` [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |
| S2 | — [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48) [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49) |
| S3 | `review_provider_terms` [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857) |
| S4 | `record_operator_review` [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274) |
| S5 | `record_operator_review` [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276) |
| S6 | `record_operator_review` [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287) |
| S7 | `clear_collection_block` [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986) |
| E1 | `review_provider_terms` [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857) |
| E2 | `record_operator_review` [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274) |
| E3 | `record_operator_review` [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276) |
| E4 | `record_operator_review` [connectors/provider_terms.py:277-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L277-L278) |
| UC-REP-26 | `review_provider_terms` [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |
