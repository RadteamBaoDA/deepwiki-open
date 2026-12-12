# Lifecycle: Goal

## Purpose and Scope

This page lists the states of Goal and the changes between them. [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

## States

- active (initial) [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43) [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)
- completed [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)
- paused [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)
- cancelled [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)

## Rules That Depend on the State

- BR-GOA-22: Rejected with "status cannot be cleared" when a status change is included in the goal update but no status value is provided [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- BR-GOA-24: A goal's status is evaluated against the states complete and completed whenever goals or tasks are deleted, updated, marked, created, accepted in a plan, viewed, or searched. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-TAS-52: Rejected with "Plan proposals can only be accepted by an active goal" when the goal's state is not active; states: active [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

