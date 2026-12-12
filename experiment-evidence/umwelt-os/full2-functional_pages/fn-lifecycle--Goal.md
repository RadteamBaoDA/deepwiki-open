# Lifecycle: Goal

## Purpose and Scope

This page lists the states of Goal and the changes between them. [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

## States

- active (initial) [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43) [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)
- completed [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)
- paused [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)
- cancelled [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)

## Rules That Depend on the State

- BR-GOA-120: Rejected with "status cannot be cleared" when the status field is listed among the fields to update and the submitted status value is None, so the status is cleared [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- BR-REP-270: Rejected with "Plan proposals can only be accepted by an active goal" when the goal status is not active [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

