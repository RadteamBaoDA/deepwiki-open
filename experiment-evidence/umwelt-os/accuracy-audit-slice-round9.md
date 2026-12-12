# Accuracy audit, round nine (slice18 vs slice17)

Source of truth: `RadteamBaoDA/Umwelt-OS` at `31d120c` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`; HEAD checked; the three modified scripts in the working tree are not read).
Pages: `slice18-functional_pages/` (new, 71 pages, claude-haiku-5-5) against `slice17-functional_pages/` (round eight).
Audit date: 2026-12-11. Read only. No `.env` read. No page or repo changed. This file is the only output.
Paths are repository-relative (`modules/tasks/…`, `modules/goals/…`, `core/auth/…`); `web/` = `apps/web/src/modules/`.

## Scope and method

- Classes C / W / V and counting units are those of rounds seven and eight (`accuracy-audit-slice-round8.md`). U stays 0 and is not shown.
- Same 18-page sample, matched by endpoint and client function. File names did not change between slice17 and slice18; several titles did (UC-GOA-02 "Create owner goal", UC-GOA-03 "Create task", UC-GOA-06 "Update goal", UC-GOA-08 "Update a task from the task form", UC-OWN-03 "Change account password", UC-AUT-04 "Sign in with email and password"). Tests: the rows of the six task use cases (GOA-01, 03, 05, 07, 08, list tasks), as in rounds seven and eight.
- Method: every sample page was diffed against slice17 after removing citation links and normalising rule ids (all rule ids were renumbered again). Every changed, added or removed statement was classed against the source. Unchanged statements keep their round-eight class. Page total = round-eight total ± the deltas. BR-list entries were compared by statement text (old id → new id) through the rule catalogue.
- R: auth is scored as its 28 page rules (17 in slice17: X5 item 2 moved the split rules back onto the page) plus the 4 GEN rules that succeed round eight's GEN-25/26/37 messages: BR-GEN-25 (origin), BR-GEN-26 and BR-GEN-37 (CSRF), BR-GEN-64 (throttle). Round eight's GEN-27 ("Authentication required …") and GEN-42 ("Password is incorrect") are now page rules (BR-AUT-10/12/20/21/25, BR-AUT-23), so they are in the 28.
- Step-1 status words: FIXED, STILL WRONG, REMOVED RIGHTLY, REMOVED BUT REAL, VAGUE.

## Step 1: every round-eight W (36) and loss

| # | Round-eight W (short) | slice18 status | Evidence / new text |
|---|---|---|---|
| 34 | Login lists the 55P03 rule with the raised 409 text | STILL WRONG | Login E6 row is now remapped: "Rejected with "Sign-in is temporarily busy; retry shortly" (HTTP 503)" (X5 item 4 reached the row). But the login BR list still links BR-GEN-42 "Rejected with "Authentication state changed; retry the request"" (`fn-rules--cap-gen`, trace `guard:core/auth/routes.py:437`); on login the user gets 503 (`core/auth/routes.py:376-385`). Side effect: the row and the rule lost their condition (no "when …", see new V). |
| 50 | BR "… or repeat a task ID" | FIXED | "Rejected with "A goal may link at most 100 unique milestone tasks" when the goal links more than 100 milestone tasks". The uncounted twin BR-GOA-46 is fixed too: "… at most two distinct goals" when more than 2 goals are linked (callers pass `sorted({…})`, `modules/tasks/public.py:377`). |
| N11-N21 | UC-GOA-08 Shown E1-E8, E11-E13 = task-list text | REMOVED RIGHTLY | All 14 Shown cells of UC-GOA-08 are empty. The wrong text is gone, but the right one ("Could not save the task changes." / "This task no longer exists or is unavailable." / on 409 "This task changed elsewhere. Your draft is retained; …", `web/tasks/task-form.tsx:146, 265-266`) is not given: the three 409 cells that were right are lost (new loss NL4). |
| N22 | UC-GOA-08 break arm 1 = task-list text | FIXED | Four arms, each a server message ("task patch must contain …", "instant timestamps …", "title cannot be cleared", "status cannot be cleared"). |
| N23-N33 | TS-UC-GOA-08-02…09, 12…14 expect the task-list text | FIXED | Each row now expects the server message of its E row (e.g. "Task not found; no data changed"), which is what the API returns. |
| N34 | Login E2 CSRF with `body.purpose` / origin | VAGUE | "Rejected with "CSRF token is invalid" when the CSRF token is invalid" (restates the message; the check is the anonymous double-submit `_valid_csrf`, `routes.py:315-316`). |
| N35 | Change password E4 CSRF with `body.purpose` | FIXED | E6 "when the CSRF check is enabled and the CSRF cookie is invalid or the stored CSRF hash does not match the supplied CSRF token" (`routes.py:533-541`). |
| N36 | Login E4 merged throttle "remaining attempts" | FIXED | Split: E4 "attempts from this address exceed 5, or the action is other than login and the global attempt count exceeds 20" (`routes.py:168-173`); E5 "a login lockout is still in place with remaining time greater than 0" (`:200-205`). |
| N37 | Change password E1 throttle | FIXED | E1 = the `_allow_attempt` condition above (change password calls it with "reauthenticate", `routes.py:666`). |
| N38 | BR-GEN-25 CSRF, one statement for 7 sites | FIXED (split) | Now one rule per site: BR-AUT-09 `google_start` with the purpose qualifier (right there, `routes.py:718-722`), BR-GEN-37 `_lock_owner_session` (C), BR-AUT-19 dependency (C), BR-GEN-26 login / create owner "when the CSRF token is invalid" (V). |
| N39 | BR-GEN-37 merged throttle | FIXED | BR-GEN-64 (`_allow_attempt`) and BR-AUT-16 (`_login_precheck`). |
| N40 | Mock "Load current task: Enabled when refreshing is set" | FIXED | "Disabled when refreshing is set" (`web/tasks/task-form.tsx:148`). |
| N41 | Mock "Delete goal: Enabled when `disabledConfirm …`" | VAGUE | "Disabled when `disabledConfirm \|\| writesPending \|\| …`": polarity right, still a code span cut at four operands. |
| N42, N43 | Mock "Edit goal" / "Refresh current goal: Enabled when `disabled`" | VAGUE | "Disabled when `disabled`": polarity right, code span. |
| N44 | Mock "Change password: Enabled when not ready or change is in progress" | FIXED | "Disabled when …" (`web/account/change-password-dialog.tsx:147`). |

Counts over the 36: FIXED 20 (50, N22, N23-N33, N35-N40, N44), REMOVED RIGHTLY 11 (N11-N21), STILL WRONG 1 (34), VAGUE 4 (N34, N41-N43), REMOVED BUT REAL 0.

### Round-eight losses

| # | Lost fact | Restored? | Where now |
|---|---|---|---|
| L-a | Edit goal E12, 422 "A goal may contain at most 100 milestone, task, and entity references" from the request | YES | UC-GOA-06 E12 (`modules/goals/public.py:689-691`); BR list +1; TS-UC-GOA-06-13 |
| L-b | Accept E14 (plan bound) and TS-UC-GOA-01-15 | YES | UC-GOA-01 E13 (`goals/public.py:907-920`); test row TS-UC-GOA-01-14 |
| L-c | Login per-address throttle row | YES | UC-AUT-04 E4 |
| L-d | Login 401 "no active account" | YES | UC-AUT-04 E9 (`routes.py:392-402`); E8 is the pre-lock check (`:372-373`), both real |
| L-e | Change password 401 conditions | YES | UC-OWN-03 E3 (owner missing, `routes.py:519-520`), E4 (session missing / foreign / expired, `:487-492`), E5 (no active account, `:524-532`) |
| L-f | "Session not found" when zero revoked; idle-timeout rule | YES | BR-AUT-18 (`routes.py:1275-1276`), BR-AUT-21 (`core/auth/dependencies.py:124-130`) |
| L-g | Field Limits "Task title at least 1 character" | NO | still only "Goal title at least 1 character" (`fn-feature--cap-3f0d8680:345`) |
| L-h | Break arms for mark / update task | PARTLY | UC-GOA-08 has 4 arms (server messages); UC-GOA-07 still 1 arm (grouped by its single Shown text) |
| (carried) | UC-GOA-03 Shown empty (`task.writeFailed`) | NO | still empty |

### Other round-eight findings

| Finding | slice18 |
|---|---|
| UC-ACC-02 E2 dead `token is None` guard (outside sample) | FIXED: only the 404 row is left (X5 item 6) |
| UC-AUT-01 E4, UC-OWN-01 E7 dead invariants (V) | unchanged (V), as the X5 report says |
| L2 deletion phase chain | FIXED: `shared --> database --> references --> verify --> complete` (`core/auth/deletion_cleanup.py:112, 130/145, 163, 178`; `deletion_worker.py:54, 120`) |
| Route placeholder / doubled parentheses | FIXED: "`DELETE /api/v1/auth/sessions/{session_id}`", "Proposed milestones (count)". Residue: the test heading puts the colon inside the code span ("`DELETE …/{session_id}:` main flow", `fn-tests--cap-fc749882:9`) |
| "for the next occurrence" (4 places) | FIXED: no hit in any page |
| CSRF `body.purpose` condition on 7 UC pages | FIXED: only on UC-AUT-02, where it belongs |
| "remaining attempts" on 6 pages | FIXED: no hit |

## Step 2: per-page deltas (page groups)

Each line: what changed against slice17, its class, and the source line for every W.

### Group A: task use cases (UC-GOA-03, 05, 07, 08)

| Page | Change | Class |
|---|---|---|
| UC-GOA-03 create task | E1 "… when the task has both a due date and a due time set" ("for the next occurrence" gone) | V→C |
| | E2-E6 conditions reworded ("create task due instant is set without a timezone offset", "entity IDs contain duplicates or more than 100 entries", "no active goal matching the goal ID exists in the caller's workspace") | C (`modules/tasks/schemas.py:30-40`, `modules/goals/public.py:413-421, 449-450`) |
| | Shown still empty on every row (`task.writeFailed`, `web/tasks/task-form.tsx:266`) | loss carried, not counted |
| UC-GOA-05 delete task | Goal back to the template "User with workspace write access delete task (Task)" | C→V |
| | **Shown E3-E5 "Task revision is stale; no deletion was replayed." removed** | −3 C; new loss NL1: the panel shows it on every 409 (`web/tasks/task-detail.tsx:180, 297`) |
| | Break arms: labels now the server messages ("task conflict", "Task revision counter …") | C (count unchanged) |
| | Steps 2-7 reworded ("marks the task as deleted, which hides it from live views while keeping its status and completion history") | C (`modules/tasks/public.py:831-832`) |
| UC-GOA-07 mark task | Step 1 "chooses to Mark (title) (state) on the Task list screen" | C→V (placeholder label as prose) |
| | Step 2 "checks that the request does not break this rule: task patch must contain …"; step 5 "The system checks the request." | C / V (as before) |
| | E5 "both due values are set" | V→C |
| | **E9 "Task link changed during update" when "the task's goal link differs from the goal reference supplied with the request"** | C→**W**: the guard compares the locked row's `goal_id` with `locator`, the goal link read earlier without a lock (`modules/tasks/public.py:553-554, 581`), so it fires when the link changed between the two reads; a request that supplies a different goal does not trigger it |
| | E6 condition is raw code ("self.entity_ids is not None and (… len(self.entity_ids) &gt; 100)") | C (presentation, see Step 5) |
| | 14 Shown cells `task.updateFailed` and the one arm | C (unchanged, `web/tasks/task-list.tsx:226-228`) |
| UC-GOA-08 update task | **14 Shown cells emptied**: 11 W (N11-N21) gone, 3 C (E9, E10, E14 "This task changed elsewhere. Your draft is retained; …") lost | −11 W, −3 C (new loss NL4, `web/tasks/task-form.tsx:146, 265`) |
| | Break arms 2 → 4, server messages | −1 W, −1 C, +4 C |
| | E5 "both due values are provided" | V→C |
| | **E9 same condition as UC-GOA-07 E9** | C→**W** (`modules/tasks/public.py:553-554, 581`) |

### Group B: goal use cases (UC-GOA-06, 02, 01)

| Page | Change | Class |
|---|---|---|
| UC-GOA-06 update goal | E12 request guard restored (L-a) | +1 C (`modules/goals/public.py:682-691`) |
| | **E9 Shown "This goal changed elsewhere. Your draft is retained; review current fields before retrying." removed** | −1 C; new loss NL2 (round-eight fix R1 undone): `web/goals/goal-form.tsx:116`, `GoalForm` is opened from `goal-detail.tsx:11, 539` |
| | BR list 18 → 19 (plan/update bound rule) | +1 C |
| | Steps 2/3 "checks that the request does not break this rule: …"; E6 raw-code condition; E11 "do not match the requested live tasks" | C (wording, see Step 5) |
| UC-GOA-02 create goal | Goal back to the template "The system creates Goal." | C→V |
| | Step 5 "validates the incoming create goal request" | V (as before) |
| UC-GOA-01 accept | E13 plan bound restored (L-b) | +1 C (`modules/goals/public.py:907-920`) |
| | **Shown removed on E8, E9, E10, E11, E15** ("Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible.") | −5 C; new loss NL3: rendered in the trigger's own screen file on every 409 (`web/goals/proposal-review.tsx:117`) |
| | E6 "If the condition is not met, the system shows "A proposal may reference at most 100 unique entities"." | C→V (no condition) |
| | E18 idempotency condition humanised ("goal ID does not match, the idempotency key is empty or longer than 128 characters, or the position is not at least 0 and below 100") | C |
| | BR list 29 → 31 (plan bound; proposal-entity rule split per site) | +2 C |
| | Unchanged V: Goal "… accept plan (Goal)", step 5 "validates the request", step 7 "recalculates completed at", E17 "Normally pre-empted by E9" | V |

### Group C: auth use cases (UC-OWN-03, UC-AUT-04)

| Page | Change | Class |
|---|---|---|
| UC-OWN-03 change password | E1 throttle = `_allow_attempt` condition | W→C (N37) |
| | E6 CSRF = `_lock_owner_session` condition | W→C (N35) |
| | E3 "no owner is found for the stale session"; E4 "no auth session …, different owner, or expired"; E5 "no active account" | V→C, +2 C (L-e, `core/auth/routes.py:487-492, 519-532`) |
| | E2 "Rejected with "Authentication state changed; retry the request"" — condition (`sqlstate 55P03`) dropped | C→V |
| | Steps 3, 5, 6, 7 reworded, all with the right messages | C |
| | BR list 14 → 16 (GEN-27 split into GEN-33, 34, 58; GEN-37 → GEN-64; GEN-25 → GEN-37) | +2 C |
| UC-AUT-04 login | E2 CSRF "when the CSRF token is invalid" | W→V (N34) |
| | E4 / E5 throttle split | W→C, +1 C (L-c) |
| | E6 Result 503, When "Rejected with "Sign-in is temporarily busy; retry shortly" (HTTP 503)" with no condition | C→V (the round-eight When was wrong text, counted C on the Result; now nothing says when) |
| | E9 "no owner is found, the password does not match, or the owner has no active account" | +1 C (L-d, `routes.py:392-402`) |
| | BR list 17 → 20 (+BR-AUT-16, BR-AUT-22, BR-GEN-52 email local/domain part) | +3 C |
| | BR list still has BR-GEN-42 (55P03, raised 409 text) | W kept (item 34) |
| | BR-GEN-27 now "Rejected when The request is rejected when account_id != 1 and not multi_workspace_enabled is TRUE" | C (garbled wording, Step 5) |
| | Step 6 "The system checks cookie and submitted." | V (unchanged) |

### Group D: feature and rule pages

| Page | Change | Class |
|---|---|---|
| F goal/task | Prose rewritten ("helps owners set strategic goals and track the tasks that support them …") | C (count unchanged) |
| | UC table goals: UC-GOA-05 and UC-GOA-02 back to the template | 2 C→V |
| | Mock "Load current task: Disabled when refreshing is set" | W→C (N40) |
| | Mock "Delete goal", "Edit goal", "Refresh current goal": "Disabled when `…`" | 3 W→V (N41-N43) |
| | "Proposed milestones (count)" | presentation fixed |
| | UC-GOA-10 filter row and arm, UC-GOA-11 Shown `goal.ownerMissing` | unchanged C |
| F auth | Prose: two new sentences, right | C |
| | UC-AUT-02 goal back to the template "The system updates Sign-in Session." | C→V |
| | Mock "Change password: Disabled when not ready or change is in progress" | W→C (N44) |
| | Route path kept in a code span | presentation fixed |
| R goal/task (94 → 103) | BR "A goal may link at most 100 unique milestone tasks" without the dedupe clause | W→C (item 50) |
| | Due XOR rules without "for the next occurrence" | V→C |
| | +9 rules from the per-site split (X5 item 2): milestone+entity bound ×2, milestone+task+entity bound ×3 (update guard, plan guard, `GoalRead` validator), proposal entity ×2, due XOR ×2, entity_ids ×2 and ×2, status cleared ×3, title cleared ×2 | +9 C (several read as duplicates, Step 5) |
| | **"Rejected with "Task link changed during update" (HTTP 409) when the task's goal link differs from the goal reference supplied with the request"** | C→**W** (`modules/tasks/public.py:553-554, 581`) |
| | Calculation rules reworded ("Goal progress is the percentage of milestones marked completed, rounded to 1 decimal place", "Day diff is the number of whole days …") | C |
| R auth (28 page + 4 GEN) | 28 page rules: 22 C, 6 V (AUT-03/06 duplicates, 07 "required format", 14 retry, 15 dead invariant "(HTTP 500)", 27 "binding is not stored") | — |
| | BR-AUT-09 CSRF with the purpose qualifier, now only for `google_start` | C (`routes.py:718-722`) |
| | BR-AUT-13 "Use logout … when the given session id is a prefix of the caller's current session identifier" | C (`routes.py:1265-1266`, `token_hash.startswith`) |
| | BR-AUT-18, BR-AUT-21 restored (L-f) | C |
| | BR-GEN-25 origin, BR-GEN-37 CSRF (`_lock_owner_session`), BR-GEN-64 throttle | C |
| | BR-GEN-26 "CSRF token is invalid when the CSRF token is invalid" | V |
| | Not scored (catalogue only): BR-GEN-42 lost its 55P03 condition ("Rejected with "Authentication state changed; retry the request"", nothing after it) | V |

### Group E: lifecycles and tests

| Page | Change | Class |
|---|---|---|
| Lifecycle Task, Goal | rule wording only | Task 13: 10/0/3, Goal 7: 7/0/0 (unchanged) |
| Lifecycle phase (Step 4 only) | chain end drawn: 4 new edges + Changes-of-State text | 10: 9/0/1 → 14: 14/0/0 |
| Lifecycle Owner, status (Step 4 only) | UC names only; BR-GEN-49 recovery rule now raw code with `!=` | unchanged (10: 9/0/1; 17: 17/0/0) |
| Tests (task-UC rows, 62 → 63) | TS-UC-GOA-08-02…15 expect the server message of each row | 11 W→C (N23-N33); 3 C stay C |
| | TS-UC-GOA-01-09…12, 01-16 expect server messages instead of `proposal.conflict` | C (count unchanged) |
| | TS-UC-GOA-01-14 plan bound restored (L-b) | +1 C, +1 V (the "Exception E13: guard" step cell, as every row) |
| | TS-UC-GOA-05-04 "The request is rejected (HTTP 409)" (was the Shown text) | C→V |
| | TS-UC-GOA-05-05/06 server messages | C |
| | Outside the task rows: TS-UC-GOA-06-10 and TS-UC-GOA-04-03 also became "The request is rejected (HTTP 409)" | not counted |

## Step 3: totals, slice17 vs slice18

Per page: n: C/W/V. Old element types = all minus arrows / break arms, Shown cells, map edges, mock elements and mock rule cells, ER, Field Limits and stored-data rows (as rounds seven and eight).

| Page (s18) | slice17 all | slice18 all | slice17 old | slice18 old |
|---|---|---|---|---|
| F: goal/task | 182: 131/4/47 | 182: 130/0/52 | 68: 37/0/31 | 68: 35/0/33 |
| F: auth | 57: 48/1/8 | 57: 48/0/9 | 14: 9/0/5 | 14: 8/0/6 |
| R: goal/task | 94: 65/1/28 | 103: 75/1/27 | = all | = all |
| R: auth (s17: 17 + 5 GEN; s18: 28 + 4 GEN) | 22: 13/2/7 | 32: 25/0/7 | = all | = all |
| Delete task UC-GOA-05 | 47: 39/0/8 | 44: 35/0/9 | 31: 27/0/4 | 31: 26/0/5 |
| Create task UC-GOA-03 | 45: 38/0/7 | 45: 39/0/6 | 34: 28/0/6 | 34: 29/0/5 |
| Mark task UC-GOA-07 | 78: 66/0/12 | 78: 65/1/12 | 54: 46/0/8 | 54: 45/1/8 |
| Update task UC-GOA-08 | 79: 57/12/10 | 67: 57/1/9 | 54: 47/0/7 | 54: 47/1/6 |
| Update goal UC-GOA-06 | 55: 47/0/8 | 56: 48/0/8 | 43: 38/0/5 | 45: 40/0/5 |
| Create goal UC-GOA-02 | 39: 30/0/9 | 39: 29/0/10 | 29: 23/0/6 | 29: 22/0/7 |
| Accept UC-GOA-01 | 83: 62/0/21 | 81: 59/0/22 | 66: 47/0/19 | 69: 49/0/20 |
| Change password UC-OWN-03 | 49: 41/2/6 | 53: 47/0/6 | 34: 28/2/4 | 38: 34/0/4 |
| Login UC-AUT-04 | 47: 35/3/9 | 52: 40/1/11 | 36: 28/3/5 | 41: 33/1/7 |
| Lifecycle Task | 13: 10/0/3 | 13: 10/0/3 | = all | = all |
| Lifecycle Goal | 7: 7/0/0 | 7: 7/0/0 | = all | = all |
| Tests (task-UC rows) | 124: 50/11/63 | 126: 61/0/65 | = all | = all |

| View | Round 8 (slice17) | Round 9 (slice18) |
|---|---|---|
| **All elements** | 1021: C 739 (72.4%) / W 36 (3.5%) / V 246 (24.1%) | **1035: C 775 (74.9%) / W 4 (0.4%) / V 256 (24.7%)** |
| All, without tests | 897: 689 (76.8%) / 25 (2.8%) / 183 (20.4%) | 909: 714 (78.5%) / 4 (0.4%) / 191 (21.0%) |
| **Old element types** | 723: C 503 (69.6%) / W 19 (2.6%) / V 201 (27.8%) | **758: C 546 (72.0%) / W 4 (0.5%) / V 208 (27.4%)** |
| Old types, without tests | 599: 453 (75.6%) / 8 (1.3%) / 138 (23.0%) | 632: 485 (76.7%) / 4 (0.6%) / 143 (22.6%) |

Read: 35 of the 36 round-eight W are gone (20 fixed, 11 removed with the wrong Shown text, 4 now vague); 3 new W appeared, all from one misread condition. The sample grew by 14 elements (+9 split rules, +10 R: auth units, +8 restored rows and BR entries, −23 Shown cells). C rises 2.5 points on all elements and 2.4 on old types. V rises slightly: template goal sentences came back on three use cases and three rows lost their condition.

| Group | slice17 | slice18 |
|---|---|---|
| Exception rows | 92: 79/4/9 | 98: 87/2/9 |
| Shown cells | 40: 29/11/0 | 17: 17/0/0 (UC-GOA-07 14, UC-OWN-03 2, UC-GOA-11 1) |
| Arrows / break arms | 124: 84/1/39 | 126: 87/0/39 |
| Mock rule / Enabled-Disabled cells | 15: 9/5/1 | 15: 11/0/4 |
| Validator rows ("next occurrence") | 31: 26/0/5 | 31: 29/0/2 |
| Other groups (mock elements, ER, map edges, stored data, Field Limits) | unchanged | unchanged |

### New W (3 in the sample)

| # | Where | Source | Cause |
|---|---|---|---|
| N45 | UC-GOA-07 E9 "Task link changed during update … when the task's goal link differs from the goal reference supplied with the request" | `modules/tasks/public.py:553-554` (guard `task.goal_id != locator`), `:581` (`locator = await _task_goal_locator(…)`, an unlocked DB read) | Model worded a guard parameter by its name (`locator`) without its provenance: the operand comes from a database read in the caller, not from the request |
| N46 | UC-GOA-08 E9, same text | same | same |
| N47 | R goal/task, the "Task link changed during update" rule | same | same |

Outside the sample (not in totals): no new W seen in the spread checks (CSRF, throttle, dead guards, Enabled/Disabled). "Delete my account: Enabled when ready is set" (`fn-feature--cap-b5c9ffed:66`) still drops `deletion.isPending` (V).

### New losses (real facts in slice17, gone in slice18)

| # | Lost fact | Source | Cause |
|---|---|---|---|
| NL1 | Delete task Shown on 409 (E3-E5) "Task revision is stale; no deletion was replayed." | `web/tasks/task-detail.tsx:180, 297` (`TaskDeleteError`, same file as the trigger) | X5 item 1 Shown binding: no text is bound unless it sits in the trigger component scope; the error panel is a sibling component that receives the mutation's error as a prop, so it fell out and the row got no text (inferred from `fn_usecases._with_ui_texts`, `trigger` + `in_scope`) |
| NL2 | Update goal E9 Shown "This goal changed elsewhere. Your draft is retained; …" (round-eight fix R1) | `web/goals/goal-form.tsx:116`; form opened from `goal-detail.tsx:539` | same |
| NL3 | Accept Shown on E8-E11, E15 "Goal revision conflict. No new acceptance was replayed; proposal and draft remain visible." | `web/goals/proposal-review.tsx:117` | same |
| NL4 | Update task Shown on 409 (E9, E10, E14) "This task changed elsewhere. Your draft is retained; …" | `web/tasks/task-form.tsx:146` | same |
| NL5 | 55P03 condition ("owner row lock not available") on change password E2, login E6 and BR-GEN-42 | `core/auth/routes.py:433-440` (`_raise_if_owner_lock_busy`) | X5 item 4 per-use-case remap rebuilt the statement as `Rejected with "<text>" (HTTP <status>)` and dropped the `when` clause; the catalogue statement lost it too |
| NL6 | Real goal sentences on UC-GOA-05, UC-GOA-02, UC-AUT-02 (were C in slice17) | — | model/template fallback (template goal returned); not a code fact, counted as C→V |

Net Shown effect: 23 W removed, 12 right Shown cells lost (NL1-NL4). The tests that followed those cells moved to server messages (C) or "The request is rejected (HTTP 409)" (V).

## Step 4: lifecycle pages

| Lifecycle | slice17 | slice18 | Findings |
|---|---|---|---|
| Task | 13: 10/0/3 | 13: 10/0/3 | Rule wording only. |
| Goal | 7: 7/0/0 | 7: 7/0/0 | Rule wording only. |
| Owner | 10: 9/0/1 | 10: 9/0/1 | UC name updated; recovery rule (BR-GEN-49) is now raw Python (`owner.account_state != "disabled" or …`), worse to read. |
| Deletion phase | 10: 9/0/1 | 14: 14/0/0 | X5 item 8 works: `shared --> database --> references --> verify --> complete`, matching `_erase_shared_stage` → `ErasureProgress("database")` (`deletion_cleanup.py:112`), database → references (`:130, 145`), references → verify (`:163`), verify with `complete=True` (`:178`) → `operation.phase = "complete"` (`deletion_worker.py:54, 120`). |
| Deletion status | 17: 17/0/0 | 17: 17/0/0 | UC name only. |

## Step 5: presentation

| Defect | slice18 | Where |
|---|---|---|
| Route path rewritten "(session id)" | FIXED | code span kept; the test heading has the colon inside the span (`fn-tests--cap-fc749882:9`) |
| "((count))" | FIXED | "Proposed milestones (count)" |
| Enabled/Disabled polarity | FIXED | code-span conditions remain (Delete goal, Edit goal, Refresh current goal, Confirm acceptance, Retry) |
| "for the next occurrence" | FIXED | — |
| Template goal sentences | WORSE | back on UC-GOA-05, UC-GOA-02, UC-AUT-02; still on GOA-01, 06, 07, 08, AUT-04, OWN-03 |
| Raw code in conditions | WORSE | UC-GOA-07/08 E6, UC-GOA-06 E6 ("self.entity_ids is not None and …"), BR-GEN-27 ("Rejected when The request is rejected when account_id != 1 …"), BR-GEN-49 |
| Rows with no condition | NEW | UC-GOA-01 E6 "If the condition is not met, the system shows …"; UC-OWN-03 E2, UC-AUT-04 E6, BR-GEN-42 (55P03) |
| Duplicate-looking rules | WORSE (by design of X5 item 2) | "status cannot be cleared … with no value" ×2 with the same wording, "title cannot be cleared" ×2, due XOR ×2, entity_ids ×2: they differ by raise site but read as duplicates; E3/E5 of UC-GOA-07/08 and E4 of UC-GOA-06 list two rule ids |
| Login E8 / E9 | NEW (right, but reads as a duplicate) | two "Email or password is incorrect" rows (pre-lock and post-lock checks) |
| "verifies cookie, submitted" | unchanged | UC-AUT-04 step 6 "The system checks cookie and submitted." |
| Steps naming a message as a rule | more of them | UC-GOA-06 steps 2-3, UC-GOA-07 step 2 ("checks that the request does not break this rule: …") |
| Mermaid / tables | no parse risk seen; no form or script tags | — |

## Remaining W (4) by cause, with a code rule that would prevent each

| # | Cause | W (all / old types) | Items | Code rule |
|---|---|---|---|---|
| 1 | Guard operand worded from a parameter name without its provenance: `locator` (an unlocked DB read in the caller) became "the goal reference supplied with the request" | 3 / 3 | N45-N47 (`modules/tasks/public.py:553-554, 581`) | For each operand of a guard condition, resolve one hop to the caller's argument expression and tag it `payload` (a request-model field or route parameter), `db` (assigned from a query or a helper that reads), or `other`; pass the tag to the phrasing step and reject (fall back to the code-built statement) a statement that uses "supplied", "given", "requested" or "in the request" for an operand not tagged `payload`. |
| 2 | Rule of the raise site still listed for a use case whose handler remaps the exception (the row is remapped, the BR list is not) | 1 / 1 | 34 (BR-GEN-42 on login; `core/auth/routes.py:376-385, 437-439`) | When a use case's walk catches a guard and re-raises it with another status/message, drop the raw rule id from that use case's BR list (the remapped row already states the outcome); keep it in the catalogue and on use cases without the catcher. |

Old-type W 4 = cause 1 (3) + cause 2 (1). Not in the 4 but worth a rule:

| Cause (not W) | Effect | Code rule |
|---|---|---|
| X5 item 1 trigger scope too narrow | 12 right Shown cells lost (NL1-NL4) | Follow the error value, not the file: from the trigger's mutation/query object (`remove`, `mutation`), collect every component that renders it or a value derived from it (`conflict = mutation.error … status === 409`) through props in the same file or one import hop, and bind texts found there; keep "no trigger component = no text" only when no such data path exists. |
| Remapped statement built without its condition | NL5 (3 rows/rules lose "when owner row lock is not available") | `remap_rule_info` should keep the raise-site condition: `Rejected with "<remapped>" (HTTP <status>) when <original condition>`; the catalogue statement keeps its own condition. |
| Template goal returned again | NL6 | no sound rule (model output); a deterministic check can only flag the template shape and re-ask. |
| Rows / rules that restate the message ("when the CSRF token is invalid") | V | Reject a `when` clause whose words are a subset of the message's words; fall back to the code-built condition. |

## What could not be checked

- Rendered UI and runtime behaviour (static reading only); page citations were not re-checked.
- Unchanged statements keep their round-eight class (per-statement classes are not on file). Counts are by hand (about ±5%).
- R: auth is scored on a different unit set than round eight (28 + 4 vs 17 + 5) because X5 item 2 moved rules between the page and the GEN catalogue; the per-page comparison is therefore approximate, the message-level W comparison is exact.
- The Shown-loss cause (NL1-NL4) is inferred from reading `api/services/wiki/understanding/fn_usecases.py:_with_ui_texts` (the X5/1 `trigger` filter); it was not traced by running the pipeline.
