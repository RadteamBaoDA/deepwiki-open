# Lifecycle: Agent Action Approval

## Purpose and Scope

This page lists the states of Agent Action Approval and the changes between them. [agents/models.py:209-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L209-L268)

## States

- approved
- cancelled
- denied
- expired
- pending (initial) [agents/models.py:209-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L209-L268)
- requires_review [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792) [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) [agents/approvals.py:108-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L108-L126) [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:425-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L425-L425) [agents/worker.py:590-590](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L590-L590) [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951) [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488)

## Changes of State

- An Agent Action Approval can move from any state to approved through the approval action that the records label as approving or denying a pending agent action approval. [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) - An Agent Action Approval can move from any state to denied through that same approval action, which the records describe as denying a pending agent action approval. [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792) - An Agent Action Approval can move from any state to expired through that same approval action. [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) - An Agent Action Approval can move from any state to pending, but the records do not name the action that causes this change. [agents/approvals.py:108-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L108-L126) - An Agent Action Approval can move from any state to requires_review through that same approval action. [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:425-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L425-L425) - A pending Agent Action Approval can be cancelled through that same approval action. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) - A pending Agent Action Approval can move to expired, but the records do not name the trigger for this change. [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951)

## Rules That Depend on the State

- BR-GEN-3319: Rejected with "Effect response status is outside the HTTP range" when the effect response status code is present but outside the HTTP range of 100 to 599 [agents/approvals.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L371-L372)
- BR-GEN-3364: Rejected (condition: row is None or run is None or effect is None or row.status != "approved") [agents/approvals.py:201-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L201-L234)
- BR-GEN-3415: Rejected with "Agent action is no longer current" when the run is missing, is not owned by this owner, is not "running", has a cancel request, has revoked evidence, has a different claim generation, or has a different auth session hash [agents/approvals.py:84-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L84-L93)
- BR-GEN-3422: Rejected (condition: run, approval or effect is missing, or run, approval or effect fields do not match the owner, session, status, expiry, tool definition, arguments or destination) [agents/approvals.py:316-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L316-L343)
- BR-GEN-4065: Rejected with "Effect outcome is not terminal" when the effect outcome state is not "succeeded", "failed" or "requires_review" [agents/approvals.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L369-L370)
- BR-OWN-122: Rejected with "Agent run is no longer active" when the run or the approval is missing, cancellation has been requested for the run, its evidence has been revoked, or the run status is "cancelled" [agents/approvals.py:577-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L577-L584) [agents/approvals.py:874-881](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L874-L881)
- BR-OWN-146: Rejected with "Approval is no longer awaiting a decision" when the approval status is not "pending" or the agent run status is not "waiting_approval" [agents/approvals.py:882-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L882-L883)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> approved : POST /api/v1/approvals/{approval_id}/approve Agent Action Approval, Deny a pending agent action approval
    ANY --> denied : POST /api/v1/approvals/{approval_id}/approve Agent Action Approval, Deny a pending agent action approval
    ANY --> expired : POST /api/v1/approvals/{approval_id}/approve Agent Action Approval, Deny a pending agent action approval
    ANY --> pending : BR-OWN-152
    ANY --> requires_review : POST /api/v1/approvals/{approval_id}/approve Agent Action Approval, Deny a pending agent action approval
    approved --> cancelled : Delete conversation
    pending --> cancelled : Delete conversation
    pending --> cancelled : POST /api/v1/approvals/{approval_id}/approve Agent Action Approval, Deny a pending agent action approval
    pending --> expired : BR-OWN-155
```

## Traceability

| Transition | Code |
|---|---|
| BR-OWN-149 | `any -> approved` [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) |
| BR-OWN-150 | `any -> denied` [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792) |
| BR-OWN-151 | `any -> expired` [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) |
| BR-OWN-152 | `any -> pending` [agents/approvals.py:108-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L108-L126) |
| BR-OWN-153 | `any -> requires_review` [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:425-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L425-L425) [agents/worker.py:590-590](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L590-L590) |
| BR-OWN-154 | `pending -> cancelled` [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) |
| BR-OWN-155 | `pending -> expired` [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951) |
| BR-CON-39 | `pending -> cancelled` [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488) |
| BR-CON-39 | `approved -> cancelled` [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488) |
