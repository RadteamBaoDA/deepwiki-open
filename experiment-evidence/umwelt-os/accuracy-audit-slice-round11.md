# Accuracy audit, round eleven (slice20 vs slice19), final round

Source of truth: `RadteamBaoDA/Umwelt-OS` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`, HEAD).
Pages: `slice20-functional_pages/` (new, 71 pages, claude-haiku-5-5) against `slice19-functional_pages/` (round ten).
Fixes under test: wave X7 (`.superpowers/sdd/2026-12-09-deepwiki-open-experiment-plan/fix-wave-x7-brief.md`, `fix-wave-x7-report.md`): NL7, NL8, NL9, N41.
Audit date: 2026-12-11. Read only. No `.env` read. No page, pipeline file or repo changed. This file is the only output.
Paths are repository-relative (`modules/tasks/…`, `modules/goals/…`, `core/auth/…`); `web/` = `apps/web/src/modules/`.

## Scope and method

- Same 18-page sample as rounds seven to ten, matched by endpoint and client function (`acceptPlan`, `createGoal`, `createTask`, `deleteTask`, `updateGoal`, `updateTask` ×2, `useChangePassword`, `login`): F goal/task (`fn-feature--cap-3f0d8680`), F auth (`fn-feature--cap-fc749882`), R goal/task (`fn-rules--cap-3f0d8680`), R auth (28 page rules of `fn-rules--cap-fc749882` + BR-GEN-33/34/45/72), UC-GOA-05, 03, 07, 08, 06, 02, 01, UC-OWN-03, UC-AUT-04, lifecycles Task and Goal, tests (task-UC rows of `fn-tests--cap-3f0d8680`). File names and rule ids are unchanged from slice19 (all 105 + 28 + GEN rules pair 1:1 by citation); titles changed again (UC-GOA-03 "Create task", UC-GOA-06 "Update goal", UC-GOA-08 "Update a task", UC-AUT-04 "POST /api/v1/auth/login Login Session").
- Method as round ten: each page diffed against slice19 after removing citation links; rule ids replaced by their catalogue statement (and, to keep the UC diffs readable, a second pass with the paired id), so BR lists compare by statement. Rule pages compared rule by rule, paired by citations. Every changed, added or removed statement was classed against the source; unchanged statements keep their round-ten class. Page total = round-ten total ± deltas.
- Classes C / W / V and counting units as in rounds seven to ten; U stays 0. Code-span conditions: C when the span names the check, V when it is a bare local. BR-list entries are classed by relevance to the use case (a catalogue statement that reads "could not be worded" does not change its entry's class; the statement is scored on the R page). "—" Shown cells are not elements.
- New presentation forms in slice20, classed by content: "when The request is rejected when …" (repair answer kept its lead-in) is C when the rest is right; "The condition of this rule could not be worded in business terms." is V.

## Step 1: round-ten losses and vague items

| # | Round-ten loss / item | Status | Evidence in slice20 |
|---|---|---|---|
| NL7 | 13 correct BR-list entries dropped by X6 item 3; list vs Rule cells disagree | **RESTORED** (13/13) | UC-GOA-05 8 → 11 (BR-GOA-46, 80, 85), 06 16 → 19 (45, 69, 73), 07 22 → 24 (66, 80), 08 22 → 24 (66, 80), 01 30 → 31 (73), F embedded UC-GOA-10 +BR-GOA-80, UC-GOA-11 +BR-GOA-41. List/Rule-cell agreement checked by script on every UC section of all 71 pages: slice19 9 sections disagree, slice20 0. Login keeps BR-GEN-50 out of its list and its E6 Rule cell is now "—" (X6 item-34 fix kept). |
| NL8 | Multi-rule rows with no condition (UC-GOA-08 E3, E5, E7; older UC-GOA-01 E6) | **RESTORED** (4/4) | UC-GOA-01 E6 by the X7 code rule: "If the number of distinct entities referenced across all tasks in the proposal is greater than 100 or the number of unique entities referenced by the proposal, collected for locking, is greater than 100, the system shows …" (`modules/goals/schemas.py:205-207`, `modules/goals/public.py:1072-1074`). UC-GOA-08 E3 "when the title is set to empty", E5 "when both due values are set", E7 "when the task cannot be located" came from model row sentences (the code rule was not needed there) |
| NL9 | Bare-local condition (7 statements) | **PARTLY** (4/7) | `goal is None` ×4 gone: UC-GOA-03 E6, 07 E11, 08 E11, BR-GOA-42 now "the goal lookup returns no active Goal whose id matches goal_id within the workspace_id of scope" (right, `modules/goals/public.py:413-421`; garbled lead-in "when The request is rejected when", see Step 4). This is the model's repair answer after the X7 echo refusal, not the X7 "the goal is not found" words. "row is None, meaning …" ×3 (UC-GOA-06 E8, 01 E7, BR-GOA-73) now read "The condition of this rule could not be worded in business terms.": still V. The X7 not-found words appear 0 times in slice20 |
| N41 | Mock "Delete goal" span cut at four operands | **RESTORED** | "Disabled when `disabledConfirm \|\| writesPending \|\| !deleteIntent \|\| deleteIntent.id !== current?.id \|\| deleteIntent.revision !== current?.revision`" (`web/goals/goal-detail.tsx:127-133`) |
| N42, N43 | Mock "Edit goal" / "Refresh current goal: Disabled when `disabled`" | NOT (out of X7 scope) | unchanged, V |
| NL6 | Template goals | PARTLY (model) | UC-OWN-03 goal now "An account owner with write access changes their password after passing authentication, password, and session checks." (C); F auth UC-AUT-06 goal "Confirm the signed-in owner's identity with their password so that the session is marked as…" (C). Still template: UC-GOA-01, 02, 05, 06, 07, 08, UC-AUT-02, 04 |
| NL10 | Model rewording lost a qualifier | PARTLY (model) | BR-GOA-66 "no goal link was found and no non-deleted task with this id exists in the workspace" (V→C, `modules/tasks/public.py:525-545`); F auth "Who Uses It" lists Visitor again (+1 C; "User" stays, V). BR-AUT-10 still "no account is found for the session owner" (V) |
| NL5 (round 10: restored by luck) | 55P03 condition | **LOST AGAIN** on UC-OWN-03 E2 and BR-GEN-50 (message alone); kept on login E6 as the code span `getattr(cause, "sqlstate", None) == "55P03"` (C, `core/auth/routes.py:433-440`) | see new losses |

## Step 2: per-page deltas (page groups)

Each line: what changed against slice19, its class, and the source line for every W or class change.

### Group A: task use cases (UC-GOA-03, 05, 07, 08)

| Page | Change | Class |
|---|---|---|
| UC-GOA-05 delete task | BR list 8 → 11: BR-GOA-46, 80, 85 back (NL7) | +3 C (`modules/tasks/public.py:795-802, 815-822`) |
| | **E3 "The condition of this rule could not be worded in business terms. (code stale_revision)"** (slice19 "Rejected when the task's revision is not equal to expected_revision (code stale_revision)") | C→V (`modules/tasks/public.py:817-822`: `task.revision != expected_revision`) |
| | **Step 2 "The system checks that the request does not break this rule: Task not found."** (slice19 "When no goal is linked, the system checks that the task still exists as a live task …") | C→V (a message, not a rule; `modules/tasks/public.py:788-802`) |
| | E1 "when no goal is given and no live task in the workspace matches the task"; E2 now prose "when the goals found for the requested goal links do not exactly match the requested goal IDs" (was raw code); E4/E5 "revision has reached the maximum … limit" | C (`modules/goals/public.py:449-450`, `modules/tasks/public.py:823-828`, `modules/goals/public.py:529-534`) |
| | Steps 3-7, postcondition reworded | C |
| | Goal still the template | V (NL6) |
| UC-GOA-03 create task | **E6 "… when The request is rejected when the goal lookup returns no active Goal whose id matches goal_id within the workspace_id of scope"** (was `goal is None`) | V→C (`modules/goals/public.py:413-421`; lead-in garbled) |
| | E1-E4 reworded, E4 prose instead of raw code | C |
| | Title "Create task"; Shown "—" ×6 (helper in `modules/shared`) | presentation / not counted |
| UC-GOA-07 mark task | BR list 22 → 24: BR-GOA-66, 80 back (NL7) | +2 C (`modules/tasks/public.py:537-544, 599-600`) |
| | **E11 goal-lookup clause** (was `goal is None`) | V→C (as UC-GOA-03 E6) |
| | Step 1 "opens Task list and chooses "Mark (title) (state)""; step 2 "checks that the task update contains at least one change besides the expected revision"; E1-E8, E10, E13, E14, C1 reworded; E7 "when no matching task exists" | C (`modules/tasks/schemas.py:70-81`, `modules/tasks/public.py:537-566, 628-629`) |
| UC-GOA-08 update task | **E3 "when the title is set to empty", E5 "when both due values are set", E7 "when the task cannot be located"** (were "If the condition is not met …") | 3 V→C (NL8; `modules/tasks/schemas.py:72-77`, `modules/tasks/public.py:537-544, 599-600, 613-614, 626-627`) |
| | **E11 goal-lookup clause** | V→C |
| | BR list 22 → 24: BR-GOA-66, 80 back (NL7) | +2 C |
| | Steps 1, 5, 6, 8, 9 reworded ("checks the update request", "reads the goal linked to the task"); title "Update a task" | class unchanged; title presentation (better) |

### Group B: goal use cases (UC-GOA-06, 02, 01)

| Page | Change | Class |
|---|---|---|
| UC-GOA-06 update goal | BR list 16 → 19: BR-GOA-45, 69, 73 back (NL7) | +3 C (`modules/goals/public.py:400-401, 656-667`) |
| | E8 "The condition of this rule could not be worded in business terms." (was "row is None, meaning …") | V (unchanged class; NL9 not restored, `modules/goals/public.py:391-401`) |
| | E4 "when the status is included in the patch but has no value"; E9 "rejected as a goal conflict when the expected revision does not match the goal's current revision"; E1-E3, E5-E7, E10-E12, C1 reworded | C (`modules/goals/schemas.py:80-97`, `modules/goals/public.py:656-672, 682-691`, `modules/tasks/public.py:942-966`). E7 "combined number of milestones and entity references exceeds 100" drops "both supplied" (`schemas.py:92-97`), but each list is capped at 100, so one list alone cannot exceed: still C |
| | Step 2 states the rule in words; title "Update goal" | C / presentation |
| UC-GOA-02 create goal | Step 5 "receives the goal creation request" (was "validates the submitted goal request") | V (unchanged class) |
| | E1-E4, C1, steps 1-2, 6-7 reworded | C |
| | Goal still the template | V |
| UC-GOA-01 accept | **E6 joined condition** (X7 item 2, the only row in the sample where the code rule fired) | V→C (`modules/goals/schemas.py:205-207`, `modules/goals/public.py:1072-1074`) |
| | E7 "could not be worded" (was "row is None, meaning …") | V (unchanged class) |
| | E17 goal-lookup clause (was `goal is None`) "… Normally pre-empted by E9." | V (unchanged: the round-nine reason for V, the pre-empted note, is still there) |
| | E18 "the payload's goal ID does not equal goal_id, the key is empty or longer than 128 characters, or the position is less than 0 or at least 100" (prose, lead-in garbled) | C (`modules/tasks/public.py:412-413`) |
| | BR list 30 → 31: BR-GOA-73 back (NL7) | +1 C |
| | E1-E5, E8-E15, E19, C1 reworded | C (`modules/goals/public.py:867-872, 921-938, 1016-1031`) |
| | Unchanged V: template goal, step 5, step 7 | V |

### Group C: auth use cases (UC-OWN-03, UC-AUT-04)

| Page | Change | Class |
|---|---|---|
| UC-OWN-03 change password | **Goal "An account owner with write access changes their password after passing authentication, password, and session checks."** (was template) | V→C |
| | **E2 "Rejected with "Authentication state changed; retry the request"" — 55P03 condition gone** (BR-GEN-50 too) | C→V (`core/auth/routes.py:433-440`) |
| | E5 "owner's account is not active under the current multi-workspace setting" | C (`core/auth/routes.py:524-532`, `get_active_account(…, multi_workspace_enabled=…)`) |
| | E1, step 3 "attempts from the address exceed 5, or … a non-login action sees a global count above 20" | C (`core/auth/routes.py:167-172`) |
| | E4, E6, E9 reworded; step 7 "creates and deletes Login Sessions and updates the Account Owner's password" (less specific than slice19, still right) | C |
| | Entity label "Login Session" | presentation |
| UC-AUT-04 login | E6 "when `getattr(cause, "sqlstate", None) == "55P03"`"; Rule cell "—" (X7 item 1, list and cell agree) | C (span names the check, `core/auth/routes.py:433-440`) |
| | E4, E5 ("login attempt lock still has remaining time greater than zero"), E7-E9, steps 1, 2, 7, 8 reworded | C (`core/auth/routes.py:167-205, 372-402`) |
| | **Title "POST /api/v1/auth/login Login Session"** (was "Sign in with password") | presentation (worse) |
| | Unchanged V: template goal, step 6 | V |

### Group D: feature and rule pages

| Page | Change | Class |
|---|---|---|
| F goal/task | Prose rewritten: "lets business owners plan and track their own goals and the actionable tasks that support them"; "list, view, search, create, update, and delete goals and tasks" | C (2 sentences, as before) |
| | Embedded BR lists: UC-GOA-11 +BR-GOA-41, UC-GOA-10 +BR-GOA-80 (NL7) | +2 C (`modules/goals/public.py:737-738`, `modules/tasks/public.py:680-681`) |
| | Mock "Delete goal" span whole (N41) | V→C |
| | N42, N43 unchanged; UC names in map, table and mock | V / presentation |
| | 8 older template rows "If the condition is not met, the system shows …" (unchanged since slice19; judged below) | V ×8 (unchanged class) |
| F auth | Prose "Visitors can sign in with a password or with their Google account. That confirmation marks the session as recently authenticated." | C ×2 (login creates the session with `reauthenticated_at=now`, `core/auth/routes.py:405-410`; "That confirmation" dangles) |
| | Who Uses It: + "Visitor" (NL10) | +1 C ("User" stays V) |
| | UC-AUT-06 goal "Confirm the signed-in owner's identity with their password so that the session is marked as…" (was template) | V→C (`core/auth/routes.py:630-646`) |
| | UC names "POST /api/v1/auth/login Login Session", "… logout Login Session"; label "Login Session" | presentation |
| R goal/task (105) | **BR-GOA-42 goal-lookup clause** (was `goal is None`); **BR-GOA-66 "no goal link was found and no non-deleted task with this id exists in the workspace"** | 2 V→C (`modules/goals/public.py:413-421`, `modules/tasks/public.py:525-545`) |
| | **BR-GOA-80 "The condition of this rule could not be worded in business terms."** (was "Rejected when the task cannot be found among the workspace's live tasks") | C→V (`modules/tasks/public.py:599-600, 815-816`: `task is None` after `session.scalar(select(Task)…)`) |
| | **BR-GOA-85 "… could not be worded … (code stale_revision)"** (was "the task's revision is not equal to expected_revision") | C→V (`modules/tasks/public.py:817-822`) |
| | BR-GOA-73 "could not be worded" (was "row is None, meaning …") | V (unchanged class) |
| | ~70 other rules reworded with the same meaning (e.g. BR-GOA-43, 46, 49-52, 68, 70, 77, 79, 92, 94); Traceability now shows the code condition of the 3 unworded rules (`row is None`, `task is None`, `task.revision != expected_revision`) | C (`modules/goals/schemas.py:80-97, 200-207`, `modules/tasks/public.py:936-946`) |
| R auth (28 + 4 GEN) | **BR-AUT-25 "when the row is None, or the row's expires_at is at or before now"** (was "no matching session is found, or the session's expiry time is at or before the current time") | C→V (bare local `row`, `core/auth/dependencies.py:119-122`) |
| | **BR-AUT-13 "the supplied session identifier is the prefix of the caller's current session token"** (was "… session token hash") | C→V (`core/auth/routes.py:1266`: `auth_session.token_hash.startswith(session_id)`; the qualifier "hash" is lost) |
| | BR-AUT-20 "when The request is rejected when the authentication token is missing or empty" | C (garbled lead-in; `core/auth/dependencies.py:117-118`) |
| | BR-AUT-16, 18 ("the revocation matched no session belonging to the owner"), 21, 22, 23, 24, 28, GEN-45 reworded | C (`core/auth/routes.py:200-205, 1272-1276, 533-541`) |
| | Unchanged V: AUT-03/06 duplicates, 07, 10 "no account", 14, 15, 27 | V |
| | Not scored (catalogue): BR-GEN-50 lost the 55P03 condition again | — |

#### The 8 template rows on `fn-feature--cap-3f0d8680.md`

All 8 bind the right message and status; none has a condition. Class V (no false claim). Each has a sound code rule, because each is a single-rule row whose rule has a usable clause or a not-found raise site. X7 item 2 builds the joined condition only for rows with two or more rules, so these rows keep the old template.

| Line | UC / row | Rule | Source | Judgement | Sound code rule |
|---|---|---|---|---|---|
| 120 | UC-GOA-11 E1 "Goal not found" | BR-GOA-41 | `modules/goals/public.py:734-738` (`goal is None` after `session.scalar(select(Goal)…)`), 404 via `modules/goals/routes.py:42` | V, message right | Rule clause "no goal matching the requested goal is found in the owner's workspace", or X7 item 3 "the goal is not found" |
| 126, 181 | UC-GOA-11 / 09 C1 "A goal may contain at most 100 milestone, task, and entity references" | BR-GOA-55 | `modules/goals/schemas.py:131-136` | V, message right | Rule clause "the combined number of milestones, distinct linked tasks and entity references on the goal is greater than 100" |
| 127, 182 | UC-GOA-11 / 09 C2 "Linked task lookup requires at most 100 unique IDs" | BR-GOA-64 | `modules/tasks/public.py:916-917` (`len(task_ids) > 100 or len(set(task_ids)) != len(task_ids)`) | V, message right | The raise-site code span (complete). The rule clause "more than 100 task IDs are requested" drops the duplicate test, so the span is the better source here |
| 245 | UC-GOA-10 E1 "Invalid task filters" | BR-GOA-89 | `modules/tasks/schemas.py:162-167`, message from `modules/tasks/routes.py:104` | V, message right | Rule clause "a due-date filter bound is set but lacks a timezone offset" |
| 246 | UC-GOA-10 E2 "timezone must be a valid IANA timezone" | BR-GOA-91 | `modules/tasks/public.py:744-747` (`ZoneInfo(filter.timezone)` raises) | V, message right | Rule condition "(condition: ZoneInfo(filter.timezone) raises ZoneInfoNotFoundError or ValueError)", as a code span |
| 247 | UC-GOA-10 E3 "Task not found" | BR-GOA-80 | `modules/tasks/public.py:673-681` (`task is None` after `session.scalar(select(Task)…)`), 404 via `modules/tasks/routes.py:43` | V, message right | X7 item 3 "the task is not found" (the catalogue rule itself is unworded, so its clause cannot be reused) |

Rule: extend `joined_condition` to rows with one rule (one clause, no "or"), with the same fallbacks: the rule's clause, else its `when_code`. All 8 rows would get a C condition. There are 8 instances, all V. The rule removes no W.

### Group E: lifecycles and tests

| Page | Change | Class |
|---|---|---|
| Lifecycle Task (13) | UC name only | 13: 10/0/3 (unchanged) |
| Lifecycle Goal (7 → 8) | **New entry under "Rules That Depend on the State": "BR-GOA-101: Goal progress is the percentage of milestones marked "completed", rounded to one decimal place."** | **+1 W**: progress reads each milestone's `completed` flag (`item.get("completed") is True`, `modules/goals/public.py:296-302`), not the Goal's `status`. The page says the rule depends on the Goal state, which is false. Cause: `state_dependent_rules` (`fn_rules.py:676-694`) matches a quoted state name in the model-worded statement; slice20's statement quotes "completed" (slice19: unquoted), which equals the Goal state `completed` |
| | BR-GOA-94, 95 reworded | C |
| Lifecycle Owner, phase, status (Step 4 only) | UC names ("Delete user account", "Run scheduled account deletion sweep"), BR-ACC-07/19, BR-GEN-64/65 reworded (BR-GEN-65 with the garbled lead-in) | unchanged classes |
| Tests (task-UC rows, 126) | Only the UC headings changed (titles); every row is byte-identical after citation removal | 126: 62/0/64 (unchanged) |

## Step 3: totals, slice19 vs slice20

Per page: n: C/W/V. Old element types = all minus arrows / break arms, Shown cells, map edges, mock elements and mock rule cells, ER, Field Limits and stored-data rows (as rounds seven to ten).

| Page (s20) | slice19 all | slice20 all | slice19 old | slice20 old |
|---|---|---|---|---|
| F: goal/task | 182: 130/0/52 | 184: 133/0/51 | 66: 33/0/33 | 68: 35/0/33 |
| F: auth | 57: 47/0/10 | 58: 49/0/9 | 14: 7/0/7 | 15: 9/0/6 |
| R: goal/task | 105: 75/0/30 | 105: 75/0/30 | = all | = all |
| R: auth (28 page + 4 GEN) | 32: 25/0/7 | 32: 23/0/9 | = all | = all |
| Delete task UC-GOA-05 | 44: 35/0/9 | 47: 36/0/11 | 28: 23/0/5 | 31: 24/0/7 |
| Create task UC-GOA-03 | 45: 38/0/7 | 45: 39/0/6 | 34: 28/0/6 | 34: 29/0/5 |
| Mark task UC-GOA-07 | 79: 67/0/12 | 81: 70/0/11 | 52: 44/0/8 | 54: 47/0/7 |
| Update task UC-GOA-08 | 68: 55/0/13 | 70: 61/0/9 | 52: 42/0/10 | 54: 48/0/6 |
| Update goal UC-GOA-06 | 54: 45/0/9 | 57: 48/0/9 | 42: 36/0/6 | 45: 39/0/6 |
| Create goal UC-GOA-02 | 39: 29/0/10 | 39: 29/0/10 | 29: 22/0/7 | 29: 22/0/7 |
| Accept UC-GOA-01 | 85: 62/0/23 | 86: 64/0/22 | 68: 47/0/21 | 69: 49/0/20 |
| Change password UC-OWN-03 | 53: 48/0/5 | 53: 48/0/5 | 38: 35/0/3 | 38: 35/0/3 |
| Login UC-AUT-04 | 51: 42/0/9 | 51: 42/0/9 | 40: 35/0/5 | 40: 35/0/5 |
| Lifecycle Task | 13: 10/0/3 | 13: 10/0/3 | = all | = all |
| Lifecycle Goal | 7: 7/0/0 | 8: 7/1/0 | = all | = all |
| Tests (task-UC rows) | 126: 62/0/64 | 126: 62/0/64 | = all | = all |

| View | Round 10 (slice19) | Round 11 (slice20) | Change |
|---|---|---|---|
| **All elements** | 1040: C 777 (74.7%) / W 0 (0.0%) / V 263 (25.3%) | **1055: C 796 (75.5%) / W 1 (0.1%) / V 258 (24.5%)** | C +0.8, W +0.1, V −0.8 |
| All, without tests | 914: 715 (78.2%) / 0 (0.0%) / 199 (21.8%) | 929: 734 (79.0%) / 1 (0.1%) / 194 (20.9%) | C +0.8 |
| **Old element types** | 746: C 531 (71.2%) / W 0 (0.0%) / V 215 (28.8%) | **761: C 549 (72.1%) / W 1 (0.1%) / V 211 (27.7%)** | C +0.9, W +0.1, V −1.1 |
| Old types, without tests | 620: 469 (75.6%) / 0 (0.0%) / 151 (24.4%) | 635: 487 (76.7%) / 1 (0.2%) / 147 (23.1%) | C +1.1 |

Element count change (+15): +13 BR-list entries (NL7), +1 Who Uses It actor (Visitor), +1 lifecycle rule entry (the W).
Class changes: V→C 12 (BR-GOA-42, BR-GOA-66, UC-GOA-03 E6, 07 E11, 08 E11, 08 E3/E5/E7, 01 E6, UC-OWN-03 goal, F auth UC-AUT-06 goal, mock N41); C→V 7 (BR-GOA-80, BR-GOA-85, UC-GOA-05 E3, UC-GOA-05 step 2, BR-AUT-25, BR-AUT-13, UC-OWN-03 E2). Check: C 777 + 13 + 1 + 12 − 7 = 796; V 263 − 12 + 7 = 258.

Read: C is back above round nine (74.9% all, 72.0% old). It reaches the best value of the series: 75.5% on all elements and 72.1% on old types. X7 delivered what it targeted: all 13 NL7 entries are back, NL8 is closed, NL9 is 4 of 7, N41 is closed. One W came in, from a path X7 did not touch: a lifecycle rule list matched by text. The 7 C→V moves have three sources. The new "could not be worded" fallback accounts for 3. A model echo or a lost qualifier on auth rules accounts for 2. The 55P03 clause, lost again, and one vague step account for 2.

| Group | slice19 | slice20 |
|---|---|---|
| Exception rows (sample UCs) | 98: 84/0/14 | 98: 89/0/9 (7 V→C, 2 C→V) |
| Shown cells | 29: 29/0/0 | 29: 29/0/0 (every Shown cell in all 71 pages is identical to slice19, checked by script) |
| Arrows / break arms | 129: 90/0/39 | 129: 90/0/39 |
| BR-list entries | — | +13 C |
| Mock rule / Enabled-Disabled cells | 15: 11/0/4 | 15: 12/0/3 |
| Lifecycle rule entries | — | +1 W |

### New W

| # | Element | Source | Cause |
|---|---|---|---|
| NW1 | Lifecycle Goal, "Rules That Depend on the State": "BR-GOA-101: Goal progress is the percentage of milestones marked "completed", rounded to one decimal place." | `modules/goals/public.py:296-302`: progress counts milestones whose `completed` flag is `True`; it does not read `Goal.status` | `state_dependent_rules` (`api/services/wiki/understanding/fn_rules.py:676-694`) tests `quoted state` against `condition_text + statement`, and the statement is model text. slice20's wording quotes "completed" (slice19 did not), which equals the Goal state `completed`, so a milestone flag was listed as a Goal-state rule. Not from X7 (that path was not changed); model wording exposed an older text-match rule |

Spread checks outside the sample (not in totals): the other four lifecycle pages list only rules that test their field (Task: BR-GOA-93/96 on `status`; Owner: BR-ACC-07, BR-GEN-64/65 on `account_state`; deletion phase/status: BR-ACC-19). Shown cells: none changed in any of the 71 pages. X7 item-3 replay claims (BR-ACC-10 "the owner is not found", BR-AUT-10, BR-GOO-06) did not reach the real run: those rules kept model clauses ("is not found" occurs once, in BR-GOO-05's model sentence, right per `core/auth/routes.py:918-920`). No other new W found.

### New losses (C in slice19, V in slice20)

| # | Lost fact / quality | Instances (sample) | Source | Cause |
|---|---|---|---|---|
| NL11 | Guard rules with no raised message become "The condition of this rule could not be worded in business terms." | 3 C→V: BR-GOA-80, BR-GOA-85, UC-GOA-05 E3 (+ 3 that stay V: BR-GOA-73, UC-GOA-06 E8, UC-GOA-01 E7; outside the sample UC-GOA-04 E1, BR-GOO-18, BR-ACC-16) | `modules/tasks/public.py:599-600, 815-822`, `modules/goals/public.py:391-401` | X7 item 3 now refuses the model's `is None` echo (`fn_phrase.py:1242-1243`). When the repair also fails, a guard **with** a message gets the not-found words or the message alone (`fn_phrase.py:1284-1286`). A guard **without** one (`TaskMissing`, `GoalMissing`, code-only `TaskConflict`) goes straight to `_rule_unworded` (`:1287-1290`), with neither `_not_found` nor the raise-site code span. BR-GOA-85 is not an `is None` rule, so its refusal reason is not known (no log is kept; inferred: model variance or the X6/4 "supplied" check). slice19 had model sentences for all three |
| NL12 | 55P03 condition (NL5, round 10 "restored by luck") | 1 scored: UC-OWN-03 E2 (+ catalogue BR-GEN-50) | `core/auth/routes.py:433-440` | The model clause was not kept, and a non-remapped guard with a message keeps the message alone (X4 M5). The remapped login row gets the X6/2 code span, so login E6 stays C. Model-dependent, as round ten predicted |
| NL13 | Bare-local echo on a compound condition | 1: BR-AUT-25 "the row is None, or the row's expires_at is at or before now" | `core/auth/dependencies.py:119-122` | X7 item 3 refuses `is None` only for a rule whose whole condition is a bare-local test (`r.missing`). `row is None or row.expires_at <= now` is compound, so the echo passes |
| NL14 | Model rewording lost a qualifier | 1: BR-AUT-13 "prefix of the caller's current session token" (the check is on the token **hash**) | `core/auth/routes.py:1266` | model variance |
| NL15 | Step names a message, not a rule | 1: UC-GOA-05 step 2 "does not break this rule: Task not found." | `modules/tasks/public.py:788-802` | model step refused, template step with the outcome message (the same template is C where the message states a rule, e.g. "title cannot be cleared") |

## Step 4: presentation

| Defect | slice20 | Where |
|---|---|---|
| BR list vs Rule cells | FIXED | 9 disagreeing sections → 0 (all 71 pages) |
| Rows with no condition ("If the condition is not met …") | BETTER | 12 → 8 hits; all 8 are the single-rule rows on `fn-feature--cap-3f0d8680.md:120, 126, 127, 181, 182, 245-247` |
| Mock span cut (N41) | FIXED | whole five-operand expression |
| Raw code in conditions | BETTER | Goal-link rows/rule and UC-GOA-01 E18 are prose now; left: UC-OWN-03 E4 / BR-GEN-41 "authentication session is None, its owner_id differs from owner_id …", BR-GEN-47 `compare_digest(...)`, BR-AUT-25 "the row is None", login E6 code span |
| "when The request is rejected when …" | NEW | 0 → 21 hits (sample: BR-GOA-42, 70, BR-AUT-20, UC-GOA-03 E6, 07 E11, 08 E11, 01 E17, E18). The repair prompt asks for "ONE clause completing 'The request is rejected when ...'" (`fn_phrase.py:1252-1255`), and the model returns the lead-in as well. Content right in every sample hit |
| "The condition of this rule could not be worded in business terms." | NEW | 0 → 9 hits (NL11) |
| UC names | MIXED | better: "Update a task", "Create task", "Update goal"; worse: UC-AUT-04 "POST /api/v1/auth/login Login Session", UC-AUT-05 "POST /api/v1/auth/logout Login Session" |
| Template goal sentences | slightly better | UC-OWN-03 and UC-AUT-06 now real; 8 sample UCs still template |
| Duplicate-looking rules | unchanged | Goal title ×2, Task title ×2 (max and min rule, same sentence) |
| Mermaid / tables | no parse risk seen; no form or script tags | — |

## Remaining causes

### W causes

| # | Cause | W (all / old types) | Items | Code rule |
|---|---|---|---|---|
| 1 | Lifecycle "Rules That Depend on the State" matched by a quoted state name in the model-worded statement | 1 / 1 | NW1 (BR-GOA-101 on Lifecycle Goal) | **Sound**: in `state_dependent_rules`, test the field word and quoted states against code text only (`condition_text` / the fact's expression), not `r.statement`. BR-GOA-93/94/95/96, BR-ACC-07/19, BR-GEN-64/65 test the field in code, so they stay listed. 1 instance |

### Non-W causes (they move C↔V; they do not make the wiki state something false)

| Cause | Effect in sample | Instances | Code rule |
|---|---|---|---|
| Single-rule row with no model clause keeps the old template (the 8 rows above) | 8 V | 8 | **Sound**: run `joined_condition` for rows with one rule too (rule clause, else `when_code` / not-found words). Every one of the 8 has a usable clause or raise site |
| No-message guard falls to "could not be worded" (NL11 + NL9 remainder) | 3 C→V, 3 V kept | 6 | **Sound**: in the no-message branch (`fn_phrase.py:1287-1290`) try `_not_found` ("Rejected when the goal / task is not found") and then the raise-site code span (reject form, ≤ 160 chars, as `_guard_statement` X6/5) before `_rule_unworded`. Gives C for BR-GOA-73, 80 and the code span `task.revision != expected_revision` for BR-GOA-85 |
| Message-alone statement for a non-remapped guard (NL12) | 1 C→V | 1 (+1 catalogue) | Sound: the same raise-site code-span fallback as remapped rows (`_raise_site_clause`) when the model clause is refused. It reverses the X4 M5 decision ("unreadable condition keeps the message alone"), so it needs the owner's call |
| Bare-local echo in a compound condition (NL13) | 1 C→V | 1 (+BR-GEN-73 outside, raw since slice19) | Partly sound: apply `missing_entity` per disjunct and refuse `<local> is None` echoes for those disjuncts; the rest of the clause stays the model's |
| Repair answer keeps the "The request is rejected when" lead-in | presentation only | 21 hits, 0 class changes | Sound: strip a leading "The request is rejected when" / "Rejected when" from a guard clause in `_guard_statement` |
| Model rewording drops a qualifier (NL14, BR-AUT-10, "User" actor) | 3 V | 3 | No sound rule (model variance) |
| Template goal (NL6) | 8 UC goals V | 8 | No sound rule (model output) |
| Mock `disabled` prop (N42, N43) | 2 V | 2 | No sound rule (the prop name is the source) |
| Step names an outcome message (NL15) | 1 V | 1 | No useful rule (1 instance; the template is right where the message states a rule) |

## Verdict

**Accuracy level reached.** On the 18-page sample (1055 elements):
- W 0.1% (1 element): the functional wiki states almost nothing false.
- C 75.5% on all elements and 72.1% on old types: the best of the series (round nine 74.9 / 72.0, round ten 74.7 / 71.2).
- Without the test rows, C is 79.0% / 76.7%.

X7 met its brief:
- NL7: restored 13/13, and the BR list now agrees with the Rule cells on all 71 pages.
- NL8: restored 4/4.
- N41: restored.
- NL9: 4 of 7.
- X6 fixes: none lost (login still excludes BR-GEN-50; UC-AUT-01 and UC-OWN-03 keep it).

The one new W is outside X7's scope: an older text-match rule on lifecycle pages, exposed by new model wording.

**What stays model-dependent.**
- Template goals (8 sample UCs).
- The conditions of multi-rule rows: UC-GOA-08 E3/E5/E7 were restored by model sentences, not by the X7 code rule. The code rule fired on 1 row, UC-GOA-01 E6.
- 4 of the 7 NL9 restorations: the repair answers, with their garbled lead-in. The X7 "the <entity> is not found" words fired 0 times in this run.
- The 55P03 clause on UC-OWN-03 and BR-GEN-50, lost again this run.
- Qualifiers in reworded rules (BR-AUT-13, BR-AUT-10).
- Step wording, UC titles, the "Who Uses It" actors.
- Every rule whose model sentence is refused and whose repair fails: for a guard with no message, this now ends in "could not be worded".

**Is another code rule worth it?**
- By the round-ten test ("a remaining W cause with a sound rule and more than one instance"): **no**. The only W cause has a sound rule but one instance.
- Still, that rule is small and safe: test the state names against code text only, in `state_dependent_rules`. The owner may take it to reach W = 0 again.
- If the owner wants more completeness, two sound, cheap rules cover 14 V elements, about +1.3 points of C:
  - `joined_condition` for single-rule rows (8 instances);
  - the not-found / code-span fallback in the no-message branch (6 instances).
- Neither of the two removes a W. Everything else left (template goals, qualifiers, the 55P03 clause, the `disabled` props) has no sound code rule, or needs the owner to reverse X4 M5.

Final answer: the functional wiki is at its accuracy ceiling for code rules on this model. Any further gains are completeness, and they are optional.

## What could not be checked

- Rendered UI and runtime behaviour (static reading only); page citations were not re-checked.
- Unchanged statements keep their round-ten class (per-statement classes are not on file). Counts are by hand (about ±5%).
- No model log is kept (`slice20-functional_timeline.log`, `slice20-functional_run_report.json` have no phrasing, refusal or repair records), so the refusal reasons behind NL11 (BR-GOA-80, 85), NL12 and the repair lead-in are inferred from the code paths in `fn_phrase.py` and the page text.
- Whether NW1 should count as W or as V is a judgement call. The statement itself is right; its placement makes the false claim. It is scored W because "Rules That Depend on the State" asserts the dependency.
