# Lifecycle: Goal

## Purpose and Scope

This page lists the states of Goal and the changes between them. [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

## States

- active (initial) [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)
- completed
- paused
- cancelled [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)

## Rules That Depend on the State

- BR-GOA-101: Goal progress is the percentage of milestones marked "completed", rounded to one decimal place. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-GOA-94: Rejected with "status cannot be cleared" when the request includes the status field with no value [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- BR-GOA-95: Rejected with "Plan proposals can only be accepted by an active goal" (HTTP 409) when the goal status is not active [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

