# Accuracy audit, round ten (slice19 vs slice18)

Source of truth: `RadteamBaoDA/Umwelt-OS` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`, HEAD; working-tree script edits not read).
Pages: `slice19-functional_pages/` (new, 71 pages, claude-haiku-5-5) against `slice18-functional_pages/` (round nine).
Fixes under test: wave X6 (`.superpowers/sdd/2026-12-09-deepwiki-open-experiment-plan/fix-wave-x6-brief.md`, `fix-wave-x6-report.md`).
Audit date: 2026-12-11. Read only. No `.env` read. No page or repo changed. This file is the only output.
Paths are repository-relative (`modules/tasks/…`, `modules/goals/…`, `core/auth/…`); `web/` = `apps/web/src/modules/`.

## Scope and method

- Classes C / W / V and counting units as in rounds seven to nine (`accuracy-audit-slice-round9.md`). U stays 0 and is not shown.
- Same sample, matched by endpoint and client function: every sample UC keeps its id and its client function in slice19 (`acceptPlan`, `createGoal`, `createTask`, `deleteTask`, `updateGoal`, `updateTask` ×2, `useChangePassword`, `login`). File names are unchanged; titles changed again (UC-GOA-03 "Create owner task", UC-GOA-02 "Create goal", UC-GOA-06 "Edit goal", UC-GOA-08 "update task (Task form)", UC-AUT-04 "Sign in with password", UC-OWN-03 "Change Account Owner password"; capability titles too). Tests: the rows of the six task use cases, as before.
- Method: each sample page was diffed against slice18 after removing citation links and replacing every rule id by its catalogue statement (rule ids were renumbered again), so BR lists compare by statement. Rule pages were compared rule by rule, paired by their source citations. Every changed, added or removed statement was classed against the source; unchanged statements keep their round-nine class. Page total = round-nine total ± the deltas.
- Step-1 status words: FIXED, STILL WRONG, REMOVED RIGHTLY, REMOVED BUT REAL, VAGUE; losses YES / NO / AS DESIGNED.
- Code-span conditions (new in slice19 from the X6 fallbacks): C when the span names the check (`not _valid_csrf(request.cookies.get(CSRF_COOKIE), csrf_token, settings)`, `not _origin_allowed(origin, settings)`), V when the operand is a bare local whose meaning the page does not give (`goal is None`, "row is None, …"). This is the round-nine rule for "Disabled when `disabled`" (V).
- BR-list entries are classed by relevance to the use case, as in round nine (a reworded catalogue statement does not change the entry's class; the catalogue statement is scored on the R page).
- "—" Shown cells (X6 item 6c) are counted like round nine's empty cells: not an element.

## Step 1: round-nine W, vague items and losses

### W and vague items

| # | Round-nine item | slice19 status | Evidence / new text |
|---|---|---|---|
| N45 | UC-GOA-07 E9 "goal reference supplied with the request" (`locator`) | FIXED | "Rejected with "Task link changed during update" (HTTP 409) when the goal id changed between the first read and the locked read" — `task.goal_id != locator`, `locator` = unlocked `select(Task.goal_id)` (`modules/tasks/public.py:530-536, 553-554, 581`), task read `with_for_update` (`:589-598`) |
| N46 | UC-GOA-08 E9, same | FIXED | same text |
| N47 | R goal/task "Task link changed during update" rule | FIXED | BR-GOA-83, same text |
| 34 | Login lists BR-GEN-42 (55P03, raised 409 text) | FIXED | Login BR list 20 → 19, BR-GEN-42 (now BR-GEN-50) gone; UC-AUT-01 and UC-OWN-03 keep it. Residue: login E6's Rule cell still links BR-GEN-50 (the X6 report's concern 4 said that cell would be empty; it is not). Not counted, as in round nine |
| N34 | Login E2 CSRF "when the CSRF token is invalid" | FIXED (raw code) | "when `not _valid_csrf(request.cookies.get(CSRF_COOKIE), csrf_token, settings)`" — the anonymous double-submit check (`core/auth/routes.py:315-316`); BR-GEN-34 (was BR-GEN-26) same. Origin row/rule also a code span now (`:311-312`), still C |
| N41 | Mock "Delete goal: Disabled when `disabledConfirm \|\| writesPending \|\| …`" | VAGUE (unchanged) | span still lists four operands; the fifth (`deleteIntent.revision !== current?.revision`, `web/goals/goal-detail.tsx:127-133`) is missing |
| N42, N43 | Mock "Edit goal" / "Refresh current goal: Disabled when `disabled`" | VAGUE (unchanged) | same text |

Round-nine W 4 → 0 in the sample: 4 FIXED. Round-nine vague items: N34 fixed, N41-N43 unchanged.

### Round-nine losses

| # | Lost fact | Restored? | Where now |
|---|---|---|---|
| NL1 | Delete task Shown on 409 "Task revision is stale; no deletion was replayed." | YES | UC-GOA-05 E3, E4, E5 (`web/tasks/task-detail.tsx:180, 297`: `conflict = remove.error … status === 409`, all three rows are 409). Break arms 3-4 now show it too; TS-UC-GOA-05-04…06 expect it |
| NL2 | Update goal E9 Shown "This goal changed elsewhere. Your draft is retained; …" | YES | UC-GOA-06 E9 (`web/goals/goal-form.tsx:116`); TS-UC-GOA-06-10 |
| NL3 | Accept Shown on E8-E11, E15 "Goal revision conflict. …" | YES | UC-GOA-01 E8, E9, E10, E11, E15 (all 409; `web/goals/proposal-review.tsx:117`); TS-UC-GOA-01-09…12, 16 |
| NL4 | Update task Shown on 409 "This task changed elsewhere. Your draft is retained; …" | YES | UC-GOA-08 E9, E10, E14 (`web/tasks/task-form.tsx:146, 265`); TS-UC-GOA-08-10, 11, 15. No task-list text came back on E1-E8, E11-E13 (N11-N21 removal kept) |
| NL5 | 55P03 condition on change password E2, login E6, BR-GEN-42 | YES (all three) | "… when a cause in the exception chain reports SQLSTATE 55P03 for PostgreSQL nowait lock contention" (`core/auth/routes.py:433-440`). The catalogue rule (BR-GEN-50) has it too, although the X6 report says item 2 does not reach a catalogue statement: this run's model clause was accepted, so the restoration there is model luck, not a guarantee. Login is a `lock_timeout` wait, not NOWAIT (`:445-470`), same 55P03: wording slightly narrow, C |
| NL6 | Real goal sentences on UC-GOA-05, UC-GOA-02, UC-AUT-02 | NO | still the template ("User with workspace write access delete task (Task)", "The system creates Goal.", "The system updates auth session."); no code rule expected (X6 item 7) |
| L-g | Field Limits "Task title at least 1 character" | YES | `fn-feature--cap-3f0d8680` Field Limits: Goal title max/min, Task title max/min (BR-GOA-24/27, 25/28; `modules/tasks/schemas.py:17, 49`, `modules/goals/schemas.py:33`). Side effect: the catalogue now has two pairs of identical statements ("… must be between 1 and 500 characters long" for the max and for the min rule) |
| L-h | Break arms of mark task | YES | UC-GOA-07: 4 arms keyed by server message ("task patch must contain …", "instant timestamps …", "title cannot be cleared", "status cannot be cleared"), each showing "Task update failed. Refresh the task …" (`web/tasks/task-list.tsx:226-228`), + "10 more exceptions" |
| (carried) | Create task Shown empty | AS DESIGNED ("—") | all six rows "—": the text comes from `ownerFailureKey(mutation.error, 'task.ownerMissing', 'task.writeFailed')` (`web/tasks/task-form.tsx:266`), helper in `modules/shared`, outside the slice. The real text is "Could not save the task changes." (404 → "This task no longer exists or is unavailable."). Same "—" on the 422/404 rows of UC-GOA-06 and UC-GOA-08 |

## Step 2: per-page deltas (page groups)

Each line: what changed against slice18, its class, and the source line for every W (there is none) or class change.

### Group A: task use cases (UC-GOA-03, 05, 07, 08)

| Page | Change | Class |
|---|---|---|
| UC-GOA-05 delete task | Shown E3, E4, E5 "Task revision is stale; no deletion was replayed." (NL1) | +3 C (`web/tasks/task-detail.tsx:180, 297`) |
| | Break arms: labels "Task not found", "Goal link is missing or foreign", "task conflict", "Task revision counter …"; arms 3-4 now end in the Shown text | C (count unchanged) |
| | **BR list 11 → 8**: the two "Task not found" rules (E1) and the stale-revision rule (E3) dropped; E1/E3 Rule cells still link them | −3 C (new loss NL7, X6 item 3) |
| | E1 "when no goal is linked and no live task matches the request"; E2 now raw code "the set of row.id values from the Goal rows queried with with_for_update differs from set(goal_ids)"; E4/E5 "stored revision … read while its row is locked" | C (`modules/tasks/public.py:788-802`, `modules/goals/public.py:449-450, 529-534`) |
| | Steps 2-7 reworded (step 4 "locks the task …", step 6 "setting its deletion time") | C (`modules/tasks/public.py:803-832`) |
| | Goal still the template | V (NL6) |
| UC-GOA-03 create task | **E6 "… (HTTP 422) when `goal is None`"** (was "no active goal matching the goal ID exists in the caller's workspace") | C→V (bare local; `modules/goals/public.py:413-421`) |
| | E1-E3 reworded, E4 raw code (as UC-GOA-05 E2) | C |
| | Shown "—" on all six rows (helper in `modules/shared`) | not counted |
| | Break arms labelled by message (4) | C |
| | BR list: "Title"/"Goal title" → "Task title" ×2 (max and min) | C (count unchanged) |
| UC-GOA-07 mark task | **E9 "when the goal id changed between the first read and the locked read"** | W→C (N45) |
| | Break arms 1 → 4, server messages, each with `task.updateFailed` (L-h) | +3 C (`web/tasks/task-list.tsx:226-228`) |
| | Step 1 "chooses to mark a task in the task list with a new state" (was the placeholder label) | V→C |
| | E6 humanised ("linked entity IDs are supplied and are either not unique or number more than 100"); E10 "expected revision given in the request" (payload, right); E3 "when the title is cleared" | C (`modules/tasks/schemas.py:72-81`, `modules/tasks/public.py:555-560`) |
| | **E11 "when `goal is None`"** | C→V |
| | **BR list 24 → 22**: the two "Task not found" rules (E7) dropped; E7 Rule cell still links them | −2 C (NL7) |
| | 14 Shown cells `task.updateFailed` | C (unchanged) |
| UC-GOA-08 update task | Shown E9, E10, E14 "This task changed elsewhere. Your draft is retained; …" (NL4) | +3 C (`web/tasks/task-form.tsx:146, 265`) |
| | **E9 "goal id changed between the first read and the locked read"** | W→C (N46) |
| | **E3, E5, E7 "If the condition is not met, the system shows "title cannot be cleared" / "due_date and due_at …" / "Task not found"."** (slice18: "when the title is set to empty", "when both due values are provided", "when the task cannot be located") | 3 C→V (new loss NL8; UC-GOA-07 kept a condition on the same three rows) |
| | **E11 "when `goal is None`"** | C→V |
| | **BR list 24 → 22** (E7 rules, as UC-GOA-07) | −2 C (NL7) |
| | Steps reworded ("validates the request", "reads Goal", "updates Task"); title "update task (Task form)" | V / C unchanged; title presentation |
| | Shown "—" on the 422/404 rows | not counted |

### Group B: goal use cases (UC-GOA-06, 02, 01)

| Page | Change | Class |
|---|---|---|
| UC-GOA-06 edit goal | Shown E9 "This goal changed elsewhere. Your draft is retained; …" (NL2) | +1 C (`web/goals/goal-form.tsx:116`) |
| | **E8 "Rejected when row is None, meaning no Goal matches the request's workspace_id scope"** (was "the goal is not found in the workspace"): drops the goal id; the workspace comes from the auth scope, not the request | C→V (`modules/goals/public.py:391-401`) |
| | **BR list 19 → 16**: goal-not-found, stale-revision and revision-exhausted rules dropped (E8/E9 Rule cells still link them); the two progress rules are only reworded | −3 C (NL7) |
| | E6 humanised; E7 "when milestones and linked entity IDs are both supplied and together exceed 100" (exact: both must be non-None, `modules/goals/schemas.py:92-97`); E11/E12 reworded | C (`modules/tasks/public.py:946-966`, `modules/goals/public.py:682-691`) |
| | Break arms labelled by message (4) | C |
| UC-GOA-02 create goal | Rows E1-E4 and steps reworded; BR list "Title" → "Goal title" (two identical statements, max and min) | C (no class change) |
| | Goal still the template; step 5 "validates the submitted goal request" | V (unchanged) |
| UC-GOA-01 accept | Shown E8, E9, E10, E11, E15 "Goal revision conflict. …" (NL3) | +5 C (`web/goals/proposal-review.tsx:117`) |
| | **E7 "row is None, meaning …"** (as UC-GOA-06 E8) | C→V |
| | E17 "when `goal is None` Normally pre-empted by E9." | V (was V for "Normally pre-empted") |
| | E18 now raw code "payload.goal_id differs from goal_id, key is empty, len(key) is greater than 128, or position is not within 0 &lt;= position &lt; 100" | C (`modules/tasks/public.py:412-413`) |
| | **BR list 31 → 30**: goal-not-found rule dropped | −1 C (NL7) |
| | E8 "already accepted with a fingerprint that differs from the fingerprint of this request", E9-E15 reworded | C (`modules/goals/public.py:867-872, 1016-1031, 921-938`) |
| | Unchanged V: template goal, step 5, step 7, E6 "If the condition is not met …" | V |

### Group C: auth use cases (UC-OWN-03, UC-AUT-04)

| Page | Change | Class |
|---|---|---|
| UC-OWN-03 change password | E2 "… when a cause in the exception chain reports SQLSTATE 55P03 …" (NL5) | V→C (`core/auth/routes.py:433-440`) |
| | E4 raw code "the auth session is None, its owner_id differs from owner_id, or its expires_at is less than or equal to datetime.now(UTC)"; E3 "owner is missing"; E5 "owner's account is not active"; E6 "CSRF checking is required and the token does not match the request cookie or the session" | C (`routes.py:487-492, 519-541`) |
| | Steps 3, 5, 6 no longer quote the messages; step 7 "updates the password, revokes the owner's existing sessions, and creates a new session" | C |
| | BR list same 16; BR-GEN-27 garbled wording fixed ("the account is not the first owner account and multi-workspace access is not enabled") | C (presentation fixed) |
| UC-AUT-04 login | E2 CSRF code span `not _valid_csrf(…)` (N34) | V→C (`routes.py:315-316`) |
| | E6 503 row now has the 55P03 condition (NL5) | V→C (`routes.py:376-385, 433-440`) |
| | **BR list 20 → 19: BR-GEN-42 gone** (item 34) | −1 W |
| | E1 origin code span `not _origin_allowed(origin, settings)`; E5 "remaining login lock time … greater than zero"; E8/E9 reworded | C (`routes.py:311-312, 200-205, 372-402`) |
| | Unchanged V: template goal "creates auth session", step 6 "checks cookie and submitted" | V |

### Group D: feature and rule pages

| Page | Change | Class |
|---|---|---|
| F goal/task | Prose rewritten ("helps a signed-in owner create, track, and close out goals and their supporting tasks") | C |
| | Field Limits: + "Goal title at most 500", "title at most 500" → "Task title at most 500", + "Task title at least 1 character" (L-g) | +2 C (`modules/goals/schemas.py:33`, `modules/tasks/schemas.py:17, 49`) |
| | Embedded UC-GOA-10 / UC-GOA-11 BR lists: "Task not found" and goal-not-found rules dropped | −2 C (NL7) |
| | UC-GOA-10 break arms labelled by message (3) | C (count unchanged) |
| | Mock N41-N43 unchanged; "Load current task: Disabled when refreshing is set" kept | V / C |
| | UC names "update task (Task form)", "Create owner task" (table, map, mock button) | presentation |
| F auth | Prose rewritten, right | C |
| | **Who Uses It: "Visitor" → "User"** (login's actor is still Visitor on UC-AUT-04) | C→V |
| | UC table: "Sign-in Session" → raw "auth session"; UC-AUT-05 named "POST /api/v1/auth/logout auth session" | presentation (goals were template already) |
| R goal/task (103 → 105) | Title rules split by owner: Goal title max/min, Task title max/min (X6 item 6a) | +2 C; two pairs of identical statements |
| | BR-GOA-83 "Task link changed during update … goal id changed between the first read and the locked read" | W→C (N47) |
| | **BR-GOA-73 "row is None, meaning no Goal matches the request's workspace_id scope"**, **BR-GOA-42 "… when `goal is None`"** | 2 C→V (`modules/goals/public.py:391-401, 413-421`) |
| | **BR-GOA-66 "Rejected when the task reference is missing and no non-deleted task with that ID exists"**: the first operand is `locator`, the task's goal link read from the DB (`modules/tasks/public.py:525-545`); "task reference" names nothing on the page (slice18 said "no goal link is supplied", which X6 item 4 now refuses) | C→V |
| | BR-GOA-92 Goal link raw code; BR-GOA-70 idempotency raw code; ~45 other rules reworded with the same meaning | C |
| | BR-GOA-46 "Rejected when no goal is given and no undeleted task …" (`goal_id` is a DB read, `modules/tasks/public.py:788-802`): "given" passed the X6 item-4 check; the effective condition (no live task) is right | C (unchanged class) |
| R auth (28 page + 4 GEN) | **BR-AUT-10 "when no account is found for the session owner"** (was "no active account"): `get_active_account` also returns None for an existing inactive account (`core/auth/dependencies.py:134-140`) | C→V |
| | BR-GEN-34 (was GEN-26) CSRF code span `not _valid_csrf(…)` | V→C (N34) |
| | BR-GEN-33 origin code span; BR-GEN-45 (was 37) CSRF; BR-GEN-72 (was 64) throttle; BR-AUT-08 "when `not _google_configured(settings)`"; BR-AUT-13 "start of the caller's current session token hash" (`routes.py:1266`, `startswith`), BR-AUT-18 "cannot be found for the owner" (`:1275-1276`) | C |
| | Unchanged V: AUT-03/06 duplicates, 07, 14, 15, 27 "binding was not stored" | V |
| | Not scored: BR-GEN-50 (was 42) now carries the 55P03 condition (NL5) | — |

### Group E: lifecycles and tests

| Page | Change | Class |
|---|---|---|
| Lifecycle Task, Goal | rule wording and UC names only | Task 13: 10/0/3, Goal 7: 7/0/0 (unchanged) |
| Lifecycle Owner, phase, status (Step 4 only) | UC names ("Accept account deletion", "Erase deleted account data"); BR-GEN recovery rule rewritten from raw Python into a long but readable list | unchanged (10: 9/0/1; 14: 14/0/0; 17: 17/0/0) |
| Tests (task-UC rows, 126) | TS-UC-GOA-05-04 "The request is rejected (HTTP 409)" → "Task revision is stale; no deletion was replayed" | V→C |
| | TS-UC-GOA-05-05/06, 08-10/11/15, 01-09…12/16 now expect the Shown text instead of the server message | C (count unchanged) |
| | Outside the task rows: TS-UC-GOA-04-03 and 06-10 also moved from "The request is rejected (HTTP 409)" to the Shown text | not counted |

## Step 3: totals, slice18 vs slice19

Per page: n: C/W/V. Old element types = all minus arrows / break arms, Shown cells, map edges, mock elements and mock rule cells, ER, Field Limits and stored-data rows (as rounds seven to nine).

| Page (s19) | slice18 all | slice19 all | slice18 old | slice19 old |
|---|---|---|---|---|
| F: goal/task | 182: 130/0/52 | 182: 130/0/52 | 68: 35/0/33 | 66: 33/0/33 |
| F: auth | 57: 48/0/9 | 57: 47/0/10 | 14: 8/0/6 | 14: 7/0/7 |
| R: goal/task | 103: 75/1/27 | 105: 75/0/30 | = all | = all |
| R: auth (28 page + 4 GEN) | 32: 25/0/7 | 32: 25/0/7 | = all | = all |
| Delete task UC-GOA-05 | 44: 35/0/9 | 44: 35/0/9 | 31: 26/0/5 | 28: 23/0/5 |
| Create task UC-GOA-03 | 45: 39/0/6 | 45: 38/0/7 | 34: 29/0/5 | 34: 28/0/6 |
| Mark task UC-GOA-07 | 78: 65/1/12 | 79: 67/0/12 | 54: 45/1/8 | 52: 44/0/8 |
| Update task UC-GOA-08 | 67: 57/1/9 | 68: 55/0/13 | 54: 47/1/6 | 52: 42/0/10 |
| Edit goal UC-GOA-06 | 56: 48/0/8 | 54: 45/0/9 | 45: 40/0/5 | 42: 36/0/6 |
| Create goal UC-GOA-02 | 39: 29/0/10 | 39: 29/0/10 | 29: 22/0/7 | 29: 22/0/7 |
| Accept UC-GOA-01 | 81: 59/0/22 | 85: 62/0/23 | 69: 49/0/20 | 68: 47/0/21 |
| Change password UC-OWN-03 | 53: 47/0/6 | 53: 48/0/5 | 38: 34/0/4 | 38: 35/0/3 |
| Login UC-AUT-04 | 52: 40/1/11 | 51: 42/0/9 | 41: 33/1/7 | 40: 35/0/5 |
| Lifecycle Task | 13: 10/0/3 | 13: 10/0/3 | = all | = all |
| Lifecycle Goal | 7: 7/0/0 | 7: 7/0/0 | = all | = all |
| Tests (task-UC rows) | 126: 61/0/65 | 126: 62/0/64 | = all | = all |

| View | Round 9 (slice18) | Round 10 (slice19) |
|---|---|---|
| **All elements** | 1035: C 775 (74.9%) / W 4 (0.4%) / V 256 (24.7%) | **1040: C 777 (74.7%) / W 0 (0.0%) / V 263 (25.3%)** |
| All, without tests | 909: 714 (78.5%) / 4 (0.4%) / 191 (21.0%) | 914: 715 (78.2%) / 0 (0.0%) / 199 (21.8%) |
| **Old element types** | 758: C 546 (72.0%) / W 4 (0.5%) / V 208 (27.4%) | **746: C 531 (71.2%) / W 0 (0.0%) / V 215 (28.8%)** |
| Old types, without tests | 632: 485 (76.7%) / 4 (0.6%) / 143 (22.6%) | 620: 469 (75.6%) / 0 (0.0%) / 151 (24.4%) |

Read: all 4 round-nine W are gone (3 by the operand-origin rule, 1 by the item-34 rule) and no new W appeared. C is flat on all elements (−0.2 points) and down 0.8 on old types because two things pull against the gains: X6 item 3 dropped 13 correct BR-list entries (old type, C), and 13 statements moved C→V (8 exception rows lost a usable condition, 3 rules got a bare-local or unnamed operand, 2 model rewordings lost a qualifier). The gains are 12 restored Shown cells, 3 restored break arms, 2 Field Limits rows, 6 V→C (NL5 ×2, N34 ×2, mark-task step 1, one test row).

Element count change (+5): +12 Shown, +3 arms, +2 Field Limits, +2 split title rules, −13 BR-list entries (NL7), −1 BR-list W (item 34).
Class changes: W→C 3; V→C 6; C→V 13.

| Group | slice18 | slice19 |
|---|---|---|
| Exception rows | 98: 87/2/9 | 98: 84/0/14 |
| Shown cells | 17: 17/0/0 | 29: 29/0/0 (UC-GOA-07 14, UC-GOA-01 5, UC-GOA-05 3, UC-GOA-08 3, UC-OWN-03 2, UC-GOA-06 1, UC-GOA-11 1) |
| Arrows / break arms | 126: 87/0/39 | 129: 90/0/39 |
| BR-list entries | — | −14 (13 C, 1 W) |
| Mock rule / Enabled-Disabled cells | 15: 11/0/4 | 15: 11/0/4 |
| Field Limits rows | — | +2 C |

### New W

None in the sample. Spread checks outside the sample (not in totals): every non-"—" Shown cell in the other UC and feature pages was read (UC-ACC-01 E2/E9, UC-OWN-03 E1/E8, UC-GOA-11 E1): all bind a text the trigger screen renders for that error; no wrong binding of another component's or another mutation's text was found. "Delete my account: Enabled when ready is set" (`fn-feature--cap-b5c9ffed:66`) still drops `deletion.isPending` (V).

### New losses (C in slice18, gone or V in slice19)

| # | Lost fact / quality | Instances (sample) | Source | Cause |
|---|---|---|---|---|
| NL7 | Correct BR-list entries of rules the use case does enforce ("Task not found" ×2, goal not found, stale revision, revision exhausted) | 13 entries: UC-GOA-05 3, 07 2, 08 2, 06 3, 01 1, F goal/task (UC-GOA-10, 11) 2 | e.g. `modules/tasks/public.py:795-802, 815-822`, `modules/goals/public.py:400-401, 656-667`; routes map them at `modules/tasks/routes.py:39-60` | X6 item 3 removes a rule id when the route "catches and re-raises with another status/message". It also fires for domain exceptions that carry no user message (`TaskMissing`, `GoalMissing`, `TaskConflict` with code text): the route gives them their first status, it does not contradict a raised one. The rows still link those rules, so the page now disagrees with itself (row Rule cell vs BR list) |
| NL8 | Row condition on multi-rule rows | 3: UC-GOA-08 E3, E5, E7 now "If the condition is not met, the system shows …" (UC-GOA-07 kept "when the title is cleared", "when both a due date and a due time are provided", "when the task cannot be located" on the same rows) | `modules/tasks/schemas.py:72-77`, `modules/tasks/public.py:537-544, 599-600, 613-614` | Each of the three rows merges two rules (two rule ids in the Rule cell). When the model's row clause is not kept, the row has no single raise site, so neither the X6 code-built clause nor a rule condition is used, and the message-alone fallback remains (inferred: the run keeps no model log; same shape as the older UC-GOA-01 E6) |
| NL9 | Condition reduced to a bare local | 7: `goal is None` on UC-GOA-03 E6, 07 E11, 08 E11, BR-GOA-42 (and UC-GOA-01 E17, already V); "row is None, meaning no Goal matches the request's workspace_id scope" on UC-GOA-06 E8, 01 E7, BR-GOA-73 | `modules/goals/public.py:391-401, 413-421` | X6 code-built fallback (`_raise_site_clause` / item 5) writes the raise-site expression as is; with a bare local (`goal`, `row`) it says nothing the message does not. The "row is None, meaning …" form is the model echoing the operand names that item 4 now puts in the prompt (same echo gives the raw-but-correct "set of row.id values … with_for_update … set(goal_ids)", "payload.goal_id differs from goal_id", "auth session is None, its owner_id differs …") (inferred) |
| NL10 | Model rewording lost a qualifier | 3: BR-AUT-10 "no account" (was "no active account", `core/auth/dependencies.py:134-140`); BR-GOA-66 "the task reference is missing" for `locator` (`modules/tasks/public.py:525-545`; item 4 refused slice18's "no goal link is supplied" and the model found another loose word); F auth "Who Uses It" Visitor → "User" | as listed | model variance (no code fact lost from the index) |
| NL6 | Template goals | unchanged (not restored) | — | model output (X6 item 7: record only) |

## Step 4: presentation

| Defect | slice19 | Where |
|---|---|---|
| "—" in Shown cells | NEW (by design) | 153 cells on UC pages. Reads as "nothing is shown", while for most 422/404 rows the screen does show a text that the slice cannot see (`ownerFailureKey` in `modules/shared`); a full-repo run should fill them |
| Raw code in conditions | WORSE | UC rows E2/E4/E8 (Goal link `row.id … with_for_update … set(goal_ids)`), UC-GOA-01 E18, UC-OWN-03 E4, BR-GEN-47 `compare_digest(...)`; code spans `goal is None`, `not _valid_csrf(…)`, `not _origin_allowed(…)`, `not _google_configured(settings)`. Mostly correct (C) but not prose |
| Rows with no condition ("If the condition is not met …") | WORSE | 9 → 12 hits; new: UC-GOA-08 E3, E5, E7 |
| Duplicate-looking rules | WORSE | Goal title ×2 and Task title ×2 with the same sentence (max rule and min rule); UC BR lists show "Task title must be between 1 and 500 characters long" twice |
| BR list vs Rule cells | NEW | rows link rules that the BR list no longer lists (NL7) |
| UC names | WORSE | "update task (Task form)", "POST /api/v1/auth/logout auth session" (UC-AUT-05), entity label "auth session" instead of "Sign-in Session" |
| Template goal sentences | unchanged | UC-GOA-01, 02, 05, 06, 07, 08, UC-AUT-02, 04, UC-OWN-03 |
| Garbled BR-GEN-27 ("Rejected when The request is rejected when account_id != 1 …") | FIXED | "the account is not the first owner account and multi-workspace access is not enabled" |
| "verifies cookie, submitted" | unchanged | UC-AUT-04 step 6 "The system checks cookie and submitted." |
| Mermaid / tables | no parse risk seen; no form or script tags | — |

## Remaining W by cause

None. The sample has 0 W after round ten (round nine: 4, all closed: cause 1 "guard operand without provenance" by X6 item 4, cause 2 "rule of a remapped raise site listed" by X6 item 3).

| # | Cause | W (all / old types) | Items | Code rule |
|---|---|---|---|---|
| — | — | 0 / 0 | — | — |

Remaining causes that are not W (for the owner; they move C↔V or lose entries, they do not make the wiki state something false):

| Cause | Effect in sample | Instances | Code rule |
|---|---|---|---|
| X6 item 3 fires on domain exceptions with no raised message (NL7) | 13 correct BR-list entries gone; BR list disagrees with Rule cells | 13 | Sound: drop the rule id only when the rule statement carries a raised message (`Rejected with "<text>"`) and the remapped row's message differs from it; keep rules whose raise site has no user message (`TaskMissing`, `GoalMissing`, code-only `TaskConflict`). Also keep the list and the Rule cells from one source |
| Multi-rule row left without a condition (NL8) | 3 rows C→V (+1 older, UC-GOA-01 E6) | 4 | Sound: when a row's clause is missing, build it from its rules' own "when" clauses (dedupe, join with "or"); use the message-alone form only when no rule has a clause |
| Bare-local code span / operand echo (NL9) | 7 statements C→V | 7 | Partly sound: when the raise-site expression is `<local> is None` and the local is assigned from `select(<Entity>).where(<col> == <param>, …)` in the same function, word it "no <Entity> matches <col> …" from the query; otherwise keep the model clause if it passed the checks. The model's own echo ("row is None, meaning …") has no sound rule beyond rejecting clauses that contain a bare operand identifier, which only trades it for the code span |
| Model rewording drops a qualifier (NL10) | 3 statements C→V | 3 | No sound rule (model variance; a "lost word" check against the previous run is not a source fact) |
| Template goal (NL6) | 9 UC goals V | 9 | No sound rule (model output) |
| Mock code spans (N41-N43) | 3 V | 3 | Not reworked since round nine; the span is cut at four operands (N41) and `disabled` is a prop (N42, N43). Sound only for N41 (do not cut the span, or say "and 1 more condition") |

## Verdict

**No — the functional wiki does not need more code rules for accuracy.** The test is: some remaining W cause with a sound rule and more than one instance. After round ten there is no remaining W in the sample (0 of 1040 elements; round nine 4 of 1035), and the spread checks found none outside it. Every round-nine W and loss that X6 targeted is closed (N45-N47, item 34, N34, NL1-NL5, Field Limits, mark-task arms); only NL6 (template goals, no rule by design) and the mock code spans remain, both V.

The cost side is real but is completeness, not accuracy: C is flat (74.9% → 74.7% all, 72.0% → 71.2% old types) because X6 item 3 over-reaches (13 correct BR-list entries dropped) and the new fallbacks leave 10 conditions empty or bare (NL8, NL9). If the owner wants C back above round nine, the two cheapest fixes are the NL7 narrowing (one condition in `remap_rule_info`, 13 instances) and the NL8 row fallback (4 instances); both are sound and both have more than one instance, but neither removes a W.

## What could not be checked

- Rendered UI and runtime behaviour (static reading only); page citations were not re-checked.
- Unchanged statements keep their round-nine class (per-statement classes are not on file). Counts are by hand (about ±5%). The three UC-GOA-08 rows of NL8 are assumed C in round nine (round nine did not list them as V).
- The causes of NL8 and NL9 are inferred from the X6 report and the page text; the run keeps no model log (`slice19-functional_timeline.log`, `slice19-functional_run_report.json` have no phrasing or refusal records).
- NL5 on the catalogue rule (BR-GEN-50) came back through the model's clause, not through X6 item 2 (which the X6 report marks partial); a rerun may lose it again.
