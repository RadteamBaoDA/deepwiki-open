# Lifecycle: Goal

## Purpose and Scope

This page lists the states of Goal and the changes between them. [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)

## States

- active (initial) [goals/models.py:30-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L30-L112)
- completed
- paused
- cancelled [goals/models.py:43-43](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py#L43-L43)

## Rules That Depend on the State

- BR-GOA-125: Rejected with "status cannot be cleared" when the update clears the goal status [goals/public.py:671-672](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L671-L672)
- BR-GOA-144: Goal progress is the count of milestones whose "completed" flag is True, multiplied by 100.0 and divided by the total number of milestones, rounded to 1 decimal place. [goals/public.py:300-302](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L300-L302)
- BR-REP-298: Rejected with "Plan proposals can only be accepted by an active goal" when the goal status is not "active" [goals/public.py:1016-1019](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L1016-L1019)

