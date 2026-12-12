# UC-REP-26: Record operator review of provider terms

> Confidence note: part of this flow was inferred from code, not confirmed.

## Summary

- Id: UC-REP-26 [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
- Goal: The system updates ConnectorProviderTerms. [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
- Actors: External client [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
- Trigger: PUT /api/v1/connectors/sources/{workspace_id}/{source_id}/terms-review [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
- Side effects (conditional): ConnectorSchedule [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
- Confidence: inferred [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)

## Main Flow

1. External client submits a terms review for a connector source in a workspace. [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
2. The system checks that the review request is well formed. [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48) [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49)
3. The system checks that the request does not break this rule: Instance operator required. [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857)
4. The system checks a condition that the request must meet. [connectors/provider_terms.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L260-L261)
5. The system looks up the provider terms record and provider specification for the source and rejects the request with "Provider terms not found" if either is missing. [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274)
6. The system updates the provider terms record with the operator's review state, reviewer, review time, allowed use, evidence reference and reviewed terms version. [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287)
7. The system may update the connector schedule for the source after the review is recorded. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator required". [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857)
- If the condition is not met, the request is rejected (permission error). [connectors/provider_terms.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L260-L261)
- If the condition is not met, the system shows "Provider terms not found". [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274)
- If the condition is not met, the system shows "Review does not match the acknowledged terms version". [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276)
- If the condition is not met, the system shows "Approval requires the allowed use". [connectors/provider_terms.py:277-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L277-L278)

## Postconditions

- The system updates the provider terms record with the operator's review state, reviewer, review time, allowed use, evidence reference and reviewed terms version. [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287)
- The system may update the connector schedule for the source after the review is recorded. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)

## Business Rules

- BR-GEN-1995: Rejected when the terms version has not been acknowledged, or the declared use is not an allowed deployment use (state: acknowledged) [connectors/provider_eligibility.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L58-L59)
- BR-GEN-2732: The condition of this rule could not be worded in business terms. [connectors/provider_eligibility.py:63-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L63-L70)
- BR-REP-108: The condition of this rule could not be worded in business terms. [ingestion/_runs.py:642-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L642-L643) [ingestion/_runs.py:676-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L676-L677)
- BR-REP-109: Rejected with "Instance operator required" when the operator is not confirmed as an instance operator [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857)
- BR-REP-12: Operator terms review evidence ref must be at most 512 characters long [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48)
- BR-REP-208: Rejected with "Provider terms not found" when no record or spec is found (state None) [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274)
- BR-REP-225: The condition of this rule could not be worded in business terms. [connectors/scheduler.py:967-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L967-L968)
- BR-REP-266: Rejected with "Approval requires the allowed use" when the terms-review update or resume request has a submitted state of approved and no allowed use provided, where the state is None or approved [connectors/provider_terms.py:277-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L277-L278)
- BR-REP-29: Operator terms review reviewed terms version must be at least 1 characters long [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49)
- BR-REP-30: Schedule blocked revisions must pass its custom check [connectors/scheduler.py:984-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L984-L985)
- BR-REP-64: Rejected with "Review does not match the acknowledged terms version" when the reviewed terms version differs from the terms version of the row (state acknowledged) [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276)

## Test Scenarios

- [Test Scenarios: External data source connection and collection](fn-tests--cap-323e93ee) [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)

## Traceability

| Item | Code |
|---|---|
| S1 | `review_provider_terms` [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |
| S2 | — [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48) [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49) |
| S3 | `review_provider_terms` [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857) |
| S4 | `record_operator_review` [connectors/provider_terms.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L260-L261) |
| S5 | `record_operator_review` [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274) |
| S6 | `record_operator_review` [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287) |
| S7 | `clear_collection_block` [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986) |
| E1 | `review_provider_terms` [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857) |
| E2 | `record_operator_review` [connectors/provider_terms.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L260-L261) |
| E3 | `record_operator_review` [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274) |
| E4 | `record_operator_review` [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276) |
| E5 | `record_operator_review` [connectors/provider_terms.py:277-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L277-L278) |
| UC-REP-26 | `review_provider_terms` [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847) |
