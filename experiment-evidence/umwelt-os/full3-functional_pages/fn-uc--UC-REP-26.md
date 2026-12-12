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

1. An external client submits a terms review for a data source in a workspace. [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)
2. The system checks that the review request is well formed. [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48) [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49)
3. The system checks that the request does not break this rule: Instance operator required. [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857)
4. The system checks a condition that the request must meet. [connectors/provider_terms.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L260-L261)
5. The system looks up the provider terms for the source and confirms that they and the provider definition exist. [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274)
6. The system records the operator's review decision, reviewer, and review time on the provider terms. [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287)
7. The system may update the connector schedule as a result of the review. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)

## Alternative and Exception Flows

- If the condition is not met, the system shows "Instance operator required". [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857)
- If the condition is not met, the request is rejected (permission error). [connectors/provider_terms.py:260-261](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L260-L261)
- If no provider terms or provider definition exist for the source, the request fails with "Provider terms not found". [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274)
- If the condition is not met, the system shows "Review does not match the acknowledged terms version". [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276)
- If the review approves the terms without stating an allowed use, the request fails with "Approval requires the allowed use". [connectors/provider_terms.py:277-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L277-L278)
- Internal checks: BR-GEN-1995, BR-GEN-2732 [connectors/provider_eligibility.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L58-L59) [connectors/provider_eligibility.py:63-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L63-L70)

## Postconditions

- The system records the operator's review decision, reviewer, and review time on the provider terms. [connectors/provider_terms.py:279-287](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L279-L287)
- The system may update the connector schedule as a result of the review. [connectors/scheduler.py:986-986](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L986-L986)

## Business Rules

- BR-GEN-1995: Rejected when the terms acknowledgement version is missing, or the declared use is not one of the deployment uses [connectors/provider_eligibility.py:58-59](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L58-L59)
- BR-GEN-2732: Rejected when the terms review is missing, its state is not approved, it has no evidence reference, its reviewed terms version differs from the acknowledged terms version, or its allowed use is not a recognized use rank [connectors/provider_eligibility.py:63-70](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_eligibility.py#L63-L70)
- BR-REP-108: Rejected when the caller is not the instance operator [ingestion/_runs.py:642-643](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L642-L643) [ingestion/_runs.py:676-677](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/_runs.py#L676-L677)
- BR-REP-109: Rejected with "Instance operator required" [connectors/routes.py:856-857](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L856-L857)
- BR-REP-12: Operator terms review evidence ref must be at most 512 characters long [connectors/provider_terms.py:48-48](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L48-L48)
- BR-REP-208: Rejected with "Provider terms not found" when the provider terms row is missing or no provider spec resolves for the row's provider [connectors/provider_terms.py:273-274](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L273-L274)
- BR-REP-225: Rejected when the connector schedule is missing or has no blocked error code [connectors/scheduler.py:967-968](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L967-L968)
- BR-REP-266: Rejected with "Approval requires the allowed use" when the review state is "approved" and no allowed use is supplied [connectors/provider_terms.py:277-278](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L277-L278)
- BR-REP-29: Operator terms review reviewed terms version must be at least 1 characters long [connectors/provider_terms.py:49-49](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L49-L49)
- BR-REP-30: Schedule blocked revisions must pass its custom check [connectors/scheduler.py:984-985](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/scheduler.py#L984-L985)
- BR-REP-64: Rejected with "Review does not match the acknowledged terms version" when the reviewed terms version does not equal the terms version of the stored provider terms [connectors/provider_terms.py:275-276](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/provider_terms.py#L275-L276)

## Test Scenarios

- [Test Scenarios: External data source connector management](fn-tests--cap-323e93ee) [connectors/routes.py:845-847](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/routes.py#L845-L847)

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
