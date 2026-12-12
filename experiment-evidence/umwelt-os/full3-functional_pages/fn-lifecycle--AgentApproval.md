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

Any approval can move to approved when a user approves a pending agent action or denies a pending agent action approval. [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) Any approval can also move to denied through the same approve or deny actions. [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792) Any approval can move to expired through those actions. [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) Any approval can move back to pending. [agents/approvals.py:108-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L108-L126) Any approval can move to requires review through the approve or deny actions. [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:425-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L425-L425) A pending approval can be cancelled through the approve or deny actions. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) A pending approval can also move to expired without either of those actions. [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951) Deleting a conversation cancels a pending approval. Deleting a conversation also cancels an approval that was already approved. [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488)

## Rules That Depend on the State

- BR-GEN-2722: Rejected with "Effect response status is outside the HTTP range" when the effect response status is set and lies outside the HTTP range of 100 to 599 [agents/approvals.py:371-372](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L371-L372)
- BR-GEN-2763: Rejected (condition: row is None or run is None or effect is None or row.status != "approved") [agents/approvals.py:201-234](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L201-L234)
- BR-GEN-2804: Rejected with "Agent action is no longer current" when the run is missing, is owned by a different owner, is not running, has cancellation requested, has evidence revoked, has a different claim generation, or has a different auth session hash [agents/approvals.py:84-93](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L84-L93)
- BR-GEN-2810: Rejected (condition: run, approval or effect is missing, or run, approval or effect fields do not match the owner, session, status, expiry, tool definition, arguments or destination) [agents/approvals.py:316-343](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L316-L343)
- BR-GEN-3341: Rejected with "Effect outcome is not terminal" when the outcome state is neither succeeded, failed nor requires_review [agents/approvals.py:369-370](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L369-L370)
- BR-OWN-110: Rejected with "Agent run is no longer active" when the agent run is missing, the approval is missing, cancellation has been requested, evidence has been revoked, or the run is cancelled [agents/approvals.py:577-584](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L577-L584) [agents/approvals.py:874-881](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L874-L881)
- BR-OWN-131: Rejected with "Approval is no longer awaiting a decision" when the approval status is not "pending" or the agent run status is not "waiting_approval" [agents/approvals.py:882-883](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L882-L883)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> approved : Approve pending agent action, Deny a pending agent action approval
    ANY --> denied : Approve pending agent action, Deny a pending agent action approval
    ANY --> expired : Approve pending agent action, Deny a pending agent action approval
    ANY --> pending : BR-OWN-137
    ANY --> requires_review : Approve pending agent action, Deny a pending agent action approval
    approved --> cancelled : Delete conversation
    pending --> cancelled : Approve pending agent action, Deny a pending agent action approval
    pending --> cancelled : Delete conversation
    pending --> expired : BR-OWN-140
```

## Traceability

| Transition | Code |
|---|---|
| BR-OWN-134 | `any -> approved` [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) |
| BR-OWN-135 | `any -> denied` [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792) |
| BR-OWN-136 | `any -> expired` [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) |
| BR-OWN-137 | `any -> pending` [agents/approvals.py:108-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L108-L126) |
| BR-OWN-138 | `any -> requires_review` [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:425-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L425-L425) [agents/worker.py:590-590](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L590-L590) |
| BR-OWN-139 | `pending -> cancelled` [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) |
| BR-OWN-140 | `pending -> expired` [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951) |
| BR-CON-38 | `pending -> cancelled` [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488) |
| BR-CON-38 | `approved -> cancelled` [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488) |
