# Accuracy audit, round twelve (slice21 vs slice20), scoped recheck of wave X8

Source of truth: `RadteamBaoDA/Umwelt-OS` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`, HEAD).
Pages: `slice21-functional_pages/` (new, 71 pages, after wave X8) against `slice20-functional_pages/` (round eleven).
Fixes under test: wave X8 (`.superpowers/sdd/2026-12-09-deepwiki-open-experiment-plan/fix-wave-x8-brief.md`, `fix-wave-x8-report.md`): item 1 NW1 (state matching on code text only), item 2 one-rule rows get a condition, item 3 no-message guards try not-found words / raise-site span before "could not be worded", item 4 compound conditions worded part by part, item 5 lead-in "The request is rejected when" stripped.
Audit date: 2026-12-11. Read only. No `.env` read. No page, pipeline file or repo changed. This file is the only output.
Paths are repository-relative (`modules/tasks/…`, `modules/goals/…`, `core/auth/…`).

## Scope and method

- Same 18-page sample as rounds seven to eleven: F goal/task (`fn-feature--cap-3f0d8680`), F auth (`fn-feature--cap-fc749882`), R goal/task (`fn-rules--cap-3f0d8680`), R auth (28 page rules + BR-GEN-33/34/45/72), UC-GOA-05, 03, 07, 08, 06, 02, 01, UC-OWN-03, UC-AUT-04, lifecycles Task and Goal, tests (task-UC rows of `fn-tests--cap-3f0d8680`). File names are unchanged; all 280 rule ids pair 1:1 with slice20 by citation (script: 0 citation mismatches, 0 new, 0 gone), so an id names the same rule in both runs.
- Each sample page diffed against slice20 after removing citation links; rule pages compared rule by rule (by id, ids being stable). Every changed, added or removed statement was classed against the source; unchanged statements keep their round-eleven class. Page total = round-eleven total ± deltas.
- Classes C / W / V and counting units as in rounds seven to eleven (code-span conditions: C when the span names the check, V when it is a bare local; message alone = V; a step that names a message, not a rule = V).
- String counts (all 71 pages, checked by script): "If the condition is not met" 8 → 1; "could not be worded" 9 → 0; "when The request is rejected when" 19 lines (21 hits) → 0; form/script tags 0 → 0; "is not found" 1 → 24.

## Step 1: items under test

| Item | Status | Evidence in slice21 |
|---|---|---|
| NW1 (BR-GOA-101 on Lifecycle Goal) | **FIXED** | `fn-lifecycle--Goal.md` "Rules That Depend on the State" now lists BR-GOA-94 and BR-GOA-95 only (both test `status`: `modules/goals/schemas.py:86-87`, `modules/goals/public.py` accept path). BR-GOA-101 is gone; the element is removed (8 → 7, W 1 → 0). Task lifecycle still lists BR-GOA-93/96 |
| 8 former one-rule rows (`fn-feature--cap-3f0d8680.md:120, 126, 127, 181, 182, 245, 246, 247`) | **7 of 8 FIXED** | 120 UC-GOA-11 E1 "If the goal is not found" (`modules/goals/public.py:734-738`); 126/181 C1 "goal's milestones, distinct linked task IDs and entity references together total more than 100" (`modules/goals/schemas.py:131-136`); 127/182 C2 BR-GOA-64, see next row; 245 UC-GOA-10 E1 "an instant filter bound is set and lacks a timezone offset" (`modules/tasks/schemas.py:162-167`, message from `modules/tasks/routes.py:98-106`; the route's other filter limits are FastAPI `Query` checks that fail earlier); 247 E3 "If the task is not found" (`modules/tasks/public.py:673-681`). All 7 C. Left: 246 UC-GOA-10 E2 BR-GOA-91, still "If the condition is not met" (V; its form is `unknown`, X8 report concern 2) |
| BR-GOA-64 (C2 ×2) | **C** | Text: "If the linked task IDs to be looked up number more than 100". The raise site is `len(task_ids) > 100 or len(set(task_ids)) != len(task_ids)` (`modules/tasks/public.py:916-917`), so the duplicate test is not stated. It is still C: the duplicate disjunct is dead. All three callers pass de-duplicated IDs: `_milestone_task_ids` returns `list(dict.fromkeys(ids))` (`modules/goals/public.py:305-314`, used at :148, :740, :775); the update path builds `linked_ids` with `dict.fromkeys` (:611-613); the sync path passes `[task_id]` (:511-513). The message also says "unique". The span X8 meant to prefer was not used (the rule's own condition already lost the clause under X5/5), but nothing is lost in effect |
| BR-GOA-80 | **V→C** | "Rejected when the task is not found" (`modules/tasks/public.py:599-600, 815-816`); F row 247 and UC-GOA-05/07/08 rows agree |
| BR-GOA-85 | **V→C** | "Rejected when the task's current revision differs from the expected revision (code stale_revision)" (`modules/tasks/public.py:817-822`). Model sentence, not the X8 span (the stub replay showed the span) |
| UC-GOA-05 E3 | **V→C** | same words as BR-GOA-85 |
| Three "row is None" rules | **3 V→C** | BR-GOA-73, UC-GOA-06 E8, UC-GOA-01 E7 all read "Rejected when the goal is not found" (`modules/goals/public.py:391-401`, `_lock_goal`: `row is None` → `GoalMissing`, 404). Outside the sample UC-GOA-04 E1 is the same and right |
| BR-AUT-25 | **V→C** | "when no authentication session row is found for the token, or its expiry time is at or before the current time" (`core/auth/dependencies.py:119-122`). Model sentence, not the X8 compound words (the stub's "the auth session is not found or `row.expires_at <= now`" did not appear) |
| Lead-in strip (item 5) | **FIXED** | 0 hits. The former hits now read "when the goal is not found" (BR-GOA-42 and UC-GOA-03 E6, 07 E11, 08 E11, 01 E17) or plain clauses (BR-GOA-70, UC-GOA-01 E18 "the payload goal ID differs from the goal ID, the idempotency key is empty or longer than 128 characters, or the position is less than 0 or not less than 100", `modules/tasks/public.py:411-413`; BR-AUT-20 "when token is empty", `core/auth/dependencies.py:117-118`) |
| Compound part-by-part (item 4) | **1 right, 1 garbled** in the sample | see the X8 condition table: BR-GOA-66 is new V (NL16) |

### Every new condition text from X8 (all 71 pages)

Not-found words, joined one-rule conditions and compound wordings that are new in slice21. "Sample" = counted in the totals.

| Where | Text | Source | Verdict |
|---|---|---|---|
| F g/t 120 (sample) | If the goal is not found | `modules/goals/public.py:734-738` | true |
| F g/t 126, 181 (sample) | goal's milestones, distinct linked task IDs and entity references together total more than 100 | `modules/goals/schemas.py:131-136` | true |
| F g/t 127, 182 (sample) | linked task IDs to be looked up number more than 100 | `modules/tasks/public.py:916-917` | true in effect (duplicate disjunct dead, see above) |
| F g/t 245 (sample) | an instant filter bound is set and lacks a timezone offset | `modules/tasks/schemas.py:162-167` | true |
| F g/t 247 (sample) | If the task is not found | `modules/tasks/public.py:673-681` | true |
| BR-GOA-41, 42, 73, 80 (sample) + UC rows citing them | the goal / task is not found | `modules/goals/public.py:413-421, 391-401, 734-738`; `modules/tasks/public.py:599-600, 815-816` | true. BR-GOA-42 drops "active" from the lookup (`Goal.status == "active"`), but the message "must identify an active goal" carries it: C |
| UC-GOA-01 E6 (sample) | the proposal's distinct entity references across its tasks number more than 100 or the proposal references more than 100 unique entities | `modules/goals/schemas.py:205-207`, `modules/goals/public.py:1072-1074` | true |
| UC-GOA-07 E5 (sample) | If the task has both a due date and a due time set at the same time or both a due date and a due time are set for the task | `modules/tasks/schemas.py:37-38, 76-77` | true; the two rule clauses say the same thing (presentation) |
| BR-AUT-10 (sample), BR-GEN-37, UC-AUT-01/02/03 C1 | the active account is not found | `core/auth/dependencies.py:134-140`, `core/auth/public.py:344-348` (`get_active_account(...) is None`) | true |
| **BR-GOA-66 (sample)** | **Rejected when the task is not found and `not await session.scalar(...)`** | `modules/tasks/public.py:524-545`: `locator is None and not await session.scalar(select(Task.id)…)` | **garbled, not false**. `locator` is `select(Task.goal_id)`, a nullable column: it is None for an unlinked live task too, so "the task is not found" is the wrong reading of that part; the second part is a truncated span. The whole condition does mean "no live task with this id", so the rule as stated never rejects wrongly: V (was C, NL16) |
| BR-GOO-05 | the identity is not found or `identity.owner_id != owner.id` | `core/auth/routes.py:918-920` | true |
| BR-GOO-06, UC-GOO-02 E8 | the identity is not found | `core/auth/routes.py:1143-1145` | true |
| BR-GEN-73 | the task is not found or `row.created_at != fence.created_at` or `row.updated_at != fence.updated_at` (code record_changed) | `modules/tasks/public.py:245-256` | true (the check returns an invalid result rather than raising; same "Rejected" form as since slice19) |
| UC-GOA-04 E1 | Rejected when the goal is not found | `_lock_goal`, `modules/goals/public.py:391-401` | true |

No X8 condition text states something false.

## Step 2: per-page deltas

### Group A: task use cases

| Page | Change | Class |
|---|---|---|
| UC-GOA-05 delete task | E3 model sentence (was "could not be worded") | V→C |
| | E1 joined-style prose; E2 "when the set of row IDs in rows is not equal to set(goal_ids)" (was prose); E4 `task.revision >= MAX_REVISION`; E5 "goal.revision is greater than or equal to MAX_REVISION while the goal row lock is held"; steps 1, 3-6 reworded | C (`modules/goals/public.py:446-450`, `modules/tasks/public.py:823-828`, `modules/goals/public.py:529-534`); E2 presentation worse |
| | Step 2 "does not break this rule: Task not found." | V (unchanged, NL15) |
| UC-GOA-03 create task | E6 "when the goal is not found" (lead-in gone); E1-E4, steps 1, 5, 8 reworded | C (unchanged class) |
| UC-GOA-07 mark task | E3 "If the title is cleared", E5 joined (duplicated) clause, E7 "If the task cannot be found"; E6 code-like "entity_ids is not None and either len(set(entity_ids)) differs …"; E8 raw set test; E11 "the goal is not found"; E1, E2, E4, E10, E13, E14, C1, steps 1, 2, 5 reworded | C (unchanged classes; `modules/tasks/schemas.py:67-82`, `modules/tasks/public.py:524-545, 599-600`) |
| UC-GOA-08 update task | **E7 "The system reports that the task was not found."** (was "… when the task cannot be located") | **C→V** (outcome only, no condition; model sentence kept for this two-rule row, so the joined condition was not used) |
| | E3, E5 reworded (conditions kept); E6, E8 raw code; E11 "the goal is not found"; steps 1, 2, 5, 7; title "Update task" | C / presentation |

### Group B: goal use cases

| Page | Change | Class |
|---|---|---|
| UC-GOA-06 edit goal | **Goal "An owner with workspace write access updates an existing goal's details, milestones, linked entities, and progress, provided the change passes validation and the goal's revision is current."** (was template) | V→C (`modules/goals/schemas.py:60-97`, `modules/goals/public.py:640-700`) |
| | **E8 "Rejected when the goal is not found"** | V→C |
| | E7 now keeps "both supplied" (`modules/goals/schemas.py:90-95`); E6, E11 raw code (`modules/tasks/public.py:942-966`); E1-E5, E9, E10, E12, C1, steps 2, 5-7 reworded; title "Edit goal" | C |
| UC-GOA-02 create goal | Step 5 "validates the incoming create goal request" | V (unchanged; same form was V in round ten) |
| | E1, E2, E4, C1, steps 1, 2, 6, 7 reworded; title "Create owner goal"; goal still template | C / V unchanged |
| UC-GOA-01 accept | **E7 "Rejected when the goal is not found"** | V→C |
| | E17 "when the goal is not found Normally pre-empted by E9." | V (unchanged: the pre-empted note) |
| | E1-E6, E8-E15, E18, E19, C1 reworded; E14 "task index that is set and is at or beyond the number of tasks" (`modules/goals/public.py:921-925`) | C |

### Group C: auth use cases

| Page | Change | Class |
|---|---|---|
| UC-OWN-03 change password | **E2 "… when the sqlstate attribute found on the chained cause of the PostgreSQL error equals 55P03"** (NL12, message alone in slice20) | V→C (`core/auth/routes.py:433-440`). BR-GEN-50 (catalogue) has it again too. Model sentence, not X8 |
| | **Step 5 "The system checks that the request does not break this rule: Password is incorrect."** (was "rejects the request when the current password is incorrect") | **C→V** (names a message, not a rule; NL15 pattern) |
| | Goal "Allow a signed-in owner to replace the account password after confirming the current password, which signs out existing sessions." | C (unchanged class; `core/auth/routes.py:668-677` revokes every session, then issues a new one) |
| | E1, E4 (prose now), E5, E6 (drops "when CSRF checking is required"; change password always checks), E8, E9, steps 2, 3, 6, 7 reworded | C (`core/auth/routes.py:515-541`) |
| UC-AUT-04 login | E2 prose "the CSRF token supplied does not match the CSRF cookie" (was code span); E6 prose 55P03; E4, E5, E7, E8 reworded; title "Sign in owner account with password" (was "POST /api/v1/auth/login Login Session") | C (unchanged); title better |

### Group D: feature and rule pages

| Page | Change | Class |
|---|---|---|
| F goal/task | 7 one-rule rows now have conditions (Step 1) | 7 V→C |
| | UC table goal cell UC-GOA-06 (as the UC page, truncated) | V→C |
| | Prose rewritten ("gives owners a web app for planning personal goals …; create …, view and search them, and delete them") | C ×2 (unchanged class; "update" not named, no exclusive claim) |
| | Row 246 (BR-GOA-91) unchanged template | V |
| | UC names in map, table, mock: "Edit goal", "Update task", "Create owner goal" | presentation |
| F auth | Prose rewritten ("lets the owner … sign in, stay signed in, and sign out securely … a successful password sign-in creates a login session") | C ×2 |
| | **UC-AUT-06 goal cell "Confirm the signed-in owner's password so the account records a recent reauthentication before…"** | **C→V**: the timestamp is on the login session (`auth_session.reauthenticated_at = datetime.now(UTC)`, `core/auth/routes.py:646`), not the account. Borderline W, see Step 3 note |
| | UC names: "Sign in owner account with password", "Sign out the current user session" | presentation (better) |
| R goal/task (105) | **BR-GOA-73, 80, 85** reworded from "could not be worded" | 3 V→C |
| | **BR-GOA-66 "the task is not found and `not await session.scalar(...)`"** | **C→V** (NL16) |
| | ~60 other rules reworded with the same meaning; raw-code forms back on BR-GOA-30 (`canSave`, `mutation.isPending`), 43-45, 75, 76, 79, 86, 92, 102 | C (spans name the checks) |
| | Traceability rows of BR-GOA-73/80/85 lost their "Condition:" span | not scored |
| R auth (28 + 4 GEN) | **BR-AUT-25** model prose; **BR-AUT-10 "the active account is not found"** (was "no account is found for the session owner", V) | 2 V→C (`core/auth/dependencies.py:119-122, 134-140`) |
| | BR-AUT-20 "when token is empty" (`if not token`), 09, 11, 12, 16-19, 21, 23, 24, 26, 28; GEN-34 (prose), 45, 72 reworded | C |
| | BR-AUT-13 ("prefix of the caller's current session token"), 14, 15, 27 ("binding proof could not be stored"), 03/06, 07 | V (unchanged) |

### Group E: lifecycles and tests

| Page | Change | Class |
|---|---|---|
| Lifecycle Goal (8 → 7) | BR-GOA-101 entry removed (NW1); BR-GOA-94, 95 reworded | W element removed; 7: 7/0/0 |
| Lifecycle Task (13) | UC name; BR-GOA-93, 96 reworded | 13: 10/0/3 (unchanged) |
| Tests (126) | Only headings (UC titles) changed | 126: 62/0/64 (unchanged) |

## Step 3: totals, slice20 vs slice21

Per page: n: C/W/V. Old element types as in rounds seven to eleven.

| Page | slice20 all | slice21 all | slice20 old | slice21 old |
|---|---|---|---|---|
| F: goal/task | 184: 133/0/51 | 184: 141/0/43 | 68: 35/0/33 | 68: 43/0/25 |
| F: auth | 58: 49/0/9 | 58: 48/0/10 | 15: 9/0/6 | 15: 8/0/7 |
| R: goal/task | 105: 75/0/30 | 105: 77/0/28 | = all | = all |
| R: auth (28 + 4 GEN) | 32: 23/0/9 | 32: 25/0/7 | = all | = all |
| Delete task UC-GOA-05 | 47: 36/0/11 | 47: 37/0/10 | 31: 24/0/7 | 31: 25/0/6 |
| Create task UC-GOA-03 | 45: 39/0/6 | 45: 39/0/6 | 34: 29/0/5 | 34: 29/0/5 |
| Mark task UC-GOA-07 | 81: 70/0/11 | 81: 70/0/11 | 54: 47/0/7 | 54: 47/0/7 |
| Update task UC-GOA-08 | 70: 61/0/9 | 70: 60/0/10 | 54: 48/0/6 | 54: 47/0/7 |
| Edit goal UC-GOA-06 | 57: 48/0/9 | 57: 50/0/7 | 45: 39/0/6 | 45: 41/0/4 |
| Create goal UC-GOA-02 | 39: 29/0/10 | 39: 29/0/10 | 29: 22/0/7 | 29: 22/0/7 |
| Accept UC-GOA-01 | 86: 64/0/22 | 86: 65/0/21 | 69: 49/0/20 | 69: 50/0/19 |
| Change password UC-OWN-03 | 53: 48/0/5 | 53: 48/0/5 | 38: 35/0/3 | 38: 35/0/3 |
| Login UC-AUT-04 | 51: 42/0/9 | 51: 42/0/9 | 40: 35/0/5 | 40: 35/0/5 |
| Lifecycle Task | 13: 10/0/3 | 13: 10/0/3 | = all | = all |
| Lifecycle Goal | 8: 7/1/0 | 7: 7/0/0 | = all | = all |
| Tests (task-UC rows) | 126: 62/0/64 | 126: 62/0/64 | = all | = all |

| View | Round 11 (slice20) | Round 12 (slice21) | Change |
|---|---|---|---|
| **All elements** | 1055: C 796 (75.5%) / W 1 (0.1%) / V 258 (24.5%) | **1054: C 810 (76.9%) / W 0 (0.0%) / V 244 (23.1%)** | C +1.4, W −0.1, V −1.4 |
| All, without tests | 929: 734 (79.0%) / 1 (0.1%) / 194 (20.9%) | 928: 748 (80.6%) / 0 (0.0%) / 180 (19.4%) | C +1.6 |
| **Old element types** | 761: C 549 (72.1%) / W 1 (0.1%) / V 211 (27.7%) | **760: C 563 (74.1%) / W 0 (0.0%) / V 197 (25.9%)** | C +2.0, W −0.1, V −1.8 |
| Old types, without tests | 635: 487 (76.7%) / 1 (0.2%) / 147 (23.1%) | 634: 501 (79.0%) / 0 (0.0%) / 133 (21.0%) | C +2.3 |

Element count change (−1): the NW1 lifecycle entry is gone.
Class changes: V→C 18 (F g/t rows 120, 126, 127, 181, 182, 245, 247 and UC-GOA-06 goal cell; BR-GOA-73, 80, 85; BR-AUT-25, 10; UC-GOA-05 E3; UC-GOA-06 goal and E8; UC-GOA-01 E7; UC-OWN-03 E2). C→V 4 (F auth UC-AUT-06 goal cell, BR-GOA-66, UC-GOA-08 E7, UC-OWN-03 step 5). Check: C 796 + 18 − 4 = 810; V 258 − 18 + 4 = 244; W 1 − 1 = 0.

Of the 18 V→C, 12 come from X8 code (7 one-rule rows; the not-found words on BR-GOA-73, BR-GOA-80, UC-GOA-06 E8, UC-GOA-01 E7 and BR-AUT-10) and 6 from model wording (BR-GOA-85, UC-GOA-05 E3, BR-AUT-25, UC-OWN-03 E2, the UC-GOA-06 goal on its page and in the F table). The lead-in strip changed no class (those rows were already C). The model also gave back NL12 (55P03).

Note on the UC-AUT-06 goal cell: it says the account records the reauthentication; the code records it on the one login session (`core/auth/routes.py:646`), so it does not carry over to the owner's other sessions. Read strictly this is a wrong holder (W); read as a loose goal sentence it is imprecise (V). Scored V. If scored W, the round-12 totals are W 1 (0.1%), C unchanged.

### New W

None (0). NW1 is gone.

### New losses (C in slice20, V in slice21)

| # | Lost fact / quality | Instances (sample) | Source | Cause |
|---|---|---|---|---|
| NL16 | Compound condition worded part by part, with a wrong not-found reading and a truncated span | 1: BR-GOA-66 | `modules/tasks/public.py:524-545` (`locator is None and not await session.scalar(...)`) | X8 item 4 (`origins.missing_parts`): `locator` comes from `select(Task.goal_id)`, a nullable column, not an entity read, yet it gets "the task is not found"; the second part is emitted as a span that contains `...`. Sound rule: treat a part as a not-found read only when the select target is a mapped entity (`select(Task)`), not a column; refuse a span containing `(...)`/`await`, and fall back to the model clause or the whole-condition span. 1 instance (BR-GEN-73 and BR-GOO-05 are right) |
| NL17 | Two-rule row keeps a model sentence that drops the condition | 1: UC-GOA-08 E7 "The system reports that the task was not found." | `modules/tasks/public.py:524-545, 599-600` | model variance; X7/X8 build the joined condition only when the row has no model statement |
| NL15 (more) | Step names a message, not a rule | +1: UC-OWN-03 step 5 "does not break this rule: Password is incorrect." | `core/auth/routes.py:668-669` | same template as UC-GOA-05 step 2 |
| — | Goal sentence holder | 1: F auth UC-AUT-06 cell | `core/auth/routes.py:646` | model wording |

## Step 4: presentation

| Defect | slice21 | Where |
|---|---|---|
| Rows with no condition ("If the condition is not met …") | BETTER | 8 → 1 (`fn-feature--cap-3f0d8680.md:246`, BR-GOA-91, form `unknown`) |
| "could not be worded" | FIXED | 9 → 0 |
| "when The request is rejected when …" | FIXED | 21 hits → 0 |
| Raw code in conditions | WORSE | goal-link rows back to "the set of row IDs in rows is not equal to set(goal_ids)" (BR-GOA-92; UC-GOA-03 E4, 05 E2, 07 E8, 08 E8); `entity_ids is not None and either len(set(entity_ids)) …` (BR-GOA-75/76, UC-GOA-06/07/08 E6); BR-GOA-79 / UC-GOA-06 E11; BR-GOA-30 `canSave`, `mutation.isPending`; BR-GOA-102 `Number(a.status === 'done') - …`; `task.revision >= MAX_REVISION`; BR-GOA-66 `not await session.scalar(...)`. Better: UC-OWN-03 E4 / BR-GEN-41, BR-GEN-34 / login E2, login E6 now prose. All but BR-GOA-66 name their check, so classes stay C |
| Duplicate joined clause | NEW | UC-GOA-07 E5 "… at the same time or both a due date and a due time are set …" (BR-GOA-74 and 67 say the same) |
| UC names | BETTER | UC-AUT-04 "Sign in owner account with password", UC-AUT-05 "Sign out the current user session" (the endpoint names are gone); "Edit goal", "Update task", "Create owner goal" |
| Template goals | slightly better | UC-GOA-06 real; still template: UC-GOA-01, 02, 05, 07, 08, UC-AUT-04 (sample pages) and UC-AUT-02 |
| Mermaid / tables | no parse risk seen; no form or script tags | — |

## Verdict

**W = 0 on the 18-page sample (1054 elements); C 76.9% on all elements and 74.1% on old types, the best of the series.** X8 met its brief: NW1 fixed; 7 of 8 one-rule rows got true conditions (BR-GOA-91 left by design); every "could not be worded" and every garbled lead-in is gone; all 6 NL11/NL9 cases are C. Every new condition text X8 produced is true to the source. One X8 wording is garbled without being false (BR-GOA-66, compound part worded from a column read), and two model rewrites lost a condition or named a message (UC-GOA-08 E7, UC-OWN-03 step 5). None of these is a W.

## What could not be checked

- Rendered UI and runtime behaviour (static reading only); page citations were not re-checked.
- Unchanged statements keep their round-eleven class (per-statement classes are not on file). Counts are by hand (about ±5%).
- No model log is kept, so which texts came from the model and which from the X8 fallbacks is inferred from the wording (X8 words: "the <entity> is not found", backtick spans, joined "If …" sentences) and the X8 stub replay.
- The BR-list vs Rule-cell agreement script of round eleven was not re-run on all 71 pages; no BR list in the sample changed.
