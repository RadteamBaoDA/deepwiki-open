# Lifecycle: Assistant Response Run

## Purpose and Scope

This page lists the states of Assistant Response Run and the changes between them. [chat/models.py:139-220](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/models.py#L139-L220)

## States

### awaiting_input

The assistant response run enters the awaiting input state only from the streaming state. [chat/user_input.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L215-L215) From awaiting input, the run can move to cancelled. [chat/user_input.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L277-L277) From awaiting input, the run can also move to failed. [chat/user_input.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L324-L324) The records describe only these three transitions, so no other exits from awaiting input are covered here. [chat/user_input.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L277-L277) [chat/user_input.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L324-L324)

### cancelled

The Assistant Response Run can move to the cancelled state from any other state when an assistant response stream is cancelled. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180) A run that is awaiting input can also move directly to cancelled. [chat/user_input.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L277-L277) Because the cancellation path applies from any state, a business user can stop an assistant response stream regardless of where the run currently stands. [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180)

### failed

The Assistant Response Run can move to the failed state from three earlier states. [chat/user_input.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L324-L324) [chat/worker.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/worker.py#L442-L442) A run that is still pending can change to failed. [chat/worker.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/worker.py#L442-L442) A run that is streaming a response can change to failed. [_worker/settle.py:369-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L369-L369)

### pending

Assistant Response Run can enter the pending state from any other state. [_routes/mutation.py:251-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/mutation.py#L251-L251) A run in the streaming state can return to pending, so it waits again instead of remaining in streaming. [_worker/settle.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L81-L81) Pending is therefore the central holding point: runs move into it from any state and leave it for either failed or streaming. The records do not describe what triggers each transition or what follows a failed run, so those details are not stated here. [_routes/mutation.py:251-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/mutation.py#L251-L251) [chat/worker.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/worker.py#L442-L442)

### streaming

The assistant response run starts in a pending state and moves to streaming when it begins producing its reply. [_worker/state.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/state.py#L386-L387) From streaming, the run can move to an awaiting input state. [chat/user_input.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L215-L215) A run that is streaming can also move to a failed state. [_worker/settle.py:369-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L369-L369) Alternatively, a run that is streaming can return to pending. [_worker/settle.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L81-L81)

## Diagram

```mermaid
stateDiagram-v2
    [*] --> pending
    state "[any]" as ANY
    ANY --> cancelled : Cancel an assistant response stream
    ANY --> pending : BR-CONV-66
    awaiting_input --> cancelled : BR-CONV-67
    awaiting_input --> failed : BR-CONV-68
    pending --> failed : BR-CONV-69
    pending --> streaming : BR-CONV-70
    streaming --> awaiting_input : BR-CONV-71
    streaming --> failed : BR-CONV-72
    streaming --> pending : BR-CONV-73
```

## Traceability

| Transition | Code |
|---|---|
| BR-CONV-65 | `any -> cancelled` [chat/routes.py:871-871](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/routes.py#L871-L871) [_worker/settle.py:180-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L180-L180) [_worker/settle.py:211-211](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L211-L211) |
| BR-CONV-66 | `any -> pending` [_routes/mutation.py:251-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_routes/mutation.py#L251-L251) |
| BR-CONV-67 | `awaiting_input -> cancelled` [chat/user_input.py:277-277](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L277-L277) |
| BR-CONV-68 | `awaiting_input -> failed` [chat/user_input.py:324-324](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L324-L324) |
| BR-CONV-69 | `pending -> failed` [chat/worker.py:442-442](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/worker.py#L442-L442) |
| BR-CONV-70 | `pending -> streaming` [_worker/state.py:386-387](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/state.py#L386-L387) |
| BR-CONV-71 | `streaming -> awaiting_input` [chat/user_input.py:215-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/user_input.py#L215-L215) |
| BR-CONV-72 | `streaming -> failed` [_worker/settle.py:369-369](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L369-L369) |
| BR-CONV-73 | `streaming -> pending` [_worker/settle.py:81-81](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/chat/_worker/settle.py#L81-L81) |
