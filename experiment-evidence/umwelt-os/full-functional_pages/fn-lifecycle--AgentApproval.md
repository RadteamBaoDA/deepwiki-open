# Lifecycle: Agent Action Approval

## Purpose and Scope

This page lists the states of Agent Action Approval and the changes between them. [agents/models.py:209-268](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/models.py#L209-L268)

## States

### approved

Agent Action Approval has two documented state changes. [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) An approval can move from any state to approved when it is approved through the approval action for an agent tool invocation. The same record mentions denying an agent action approval, but it does not say which state a denial produces. [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) The records do not name a starting state or list any other states for this entity. [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122)

### cancelled

An agent action approval moves from pending to cancelled. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884)

### denied

- The move to denied can come from any earlier state of the approval, so no single prior state is required. - The denial is recorded in the context of an Agent Tool Invocation, which is the agent step the approval governs. [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792)

### expired

- An approval that is still pending changes directly to expired. [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951) - The records do not describe any transition out of expired, so this summary does not show one. [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951)

### pending

The Agent Action Approval can move into the pending state from any other state. [agents/approvals.py:108-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L108-L126) A pending approval can be cancelled, which moves it to the cancelled state. [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) A pending approval can also expire, which moves it to the expired state. [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951)

### requires_review

Agent Action Approval can enter the requires_review state from any other state. This transition is listed for two operations: approving an Agent Tool Invocation and denying an agent action approval. The available records do not describe the other states of Agent Action Approval, so this summary covers only requires_review. [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:425-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L425-L425)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> approved : POST /api/v1/approvals/{approval_id}/approve Agent Tool Invocation, Deny an agent action approval
    ANY --> denied : POST /api/v1/approvals/{approval_id}/approve Agent Tool Invocation, Deny an agent action approval
    ANY --> expired : POST /api/v1/approvals/{approval_id}/approve Agent Tool Invocation, Deny an agent action approval
    ANY --> pending : BR-REP-131
    ANY --> requires_review : POST /api/v1/approvals/{approval_id}/approve Agent Tool Invocation, Deny an agent action approval
    approved --> cancelled : Delete conversation
    pending --> cancelled : BR-REP-133
    pending --> cancelled : Delete conversation
    pending --> expired : BR-REP-134
```

## Traceability

| Transition | Code |
|---|---|
| BR-REP-128 | `any -> approved` [agents/approvals.py:789-789](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L789-L789) |
| BR-REP-129 | `any -> denied` [agents/approvals.py:792-792](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L792-L792) |
| BR-REP-130 | `any -> expired` [agents/approvals.py:619-619](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L619-L619) |
| BR-REP-131 | `any -> pending` [agents/approvals.py:108-126](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L108-L126) |
| BR-REP-132 | `any -> requires_review` [agents/approvals.py:668-668](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L668-L668) [agents/approvals.py:425-425](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L425-L425) [agents/worker.py:590-590](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/worker.py#L590-L590) |
| BR-REP-133 | `pending -> cancelled` [agents/approvals.py:884-884](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L884-L884) |
| BR-REP-134 | `pending -> expired` [agents/approvals.py:951-951](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L951-L951) |
| BR-CONV-55 | `pending -> cancelled` [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488) |
| BR-CONV-55 | `approved -> cancelled` [_public/lifecycle.py:117-122](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/lifecycle.py#L117-L122) [_public/cleanup.py:483-488](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/_public/cleanup.py#L483-L488) |
