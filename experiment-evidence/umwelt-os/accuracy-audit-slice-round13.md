# Accuracy audit, round thirteen (slice22 vs slice21), scoped check of wave X9

Source of truth: `RadteamBaoDA/Umwelt-OS` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`, HEAD).
Pages: `slice22-functional_pages/` (71 pages, after wave X9) against `slice21-functional_pages/` (round twelve).
Fix under test: wave X9 (`.superpowers/sdd/2026-12-09-deepwiki-open-experiment-plan/fix-wave-x9-report.md`): item 1 Q-FA-15 (error-code condition as a code span on non-remapped rows), item 2 Q-FA-14 (not-found words only for an entity read or a `select(Model.id)` lookup).
Audit date: 2026-12-11. Read only. No `.env` read. No page, pipeline file or repo changed. This file is the only output.
Paths are repository-relative (`modules/…`, `core/…`).

## Method

- Scoped, not a full re-score. Classes C / W / V and counting units as in round twelve.
- Scope 1 and scope 2 rows were read in both runs (citation links stripped) and judged against the source. "R12" in the tables is the class of the slice21 text. Rows inside round twelve's 18-page sample carry their round-twelve class. Rows outside the sample were judged now by the same rules.
- Scope 3: every rule row (6 rules pages) and every exception or constraint row (E*/C*, 28 use-case pages) was diffed against slice21 after stripping citations. 308 rows changed. Each one was read. Rows where the meaning moved were checked against the source. Unchanged rows keep their slice21 status (round twelve found no false X8 text on any of the 71 pages).
- Totals: round-twelve totals, with only the scope-1/2/3 elements that sit in the 18-page sample re-scored. Other changes I saw in sample pages are listed separately and kept out of the strict figure.
- String counts (71 pages, by script): "is not found" 24 → 22; "If the condition is not met" 1 → 1; "could not be worded" 0 → 0; "when The request is rejected" 0 → 0; "does not break this rule" 44 → 48; backtick spans containing `sqlstate`/`pgcode`/`errno`/`code` 0 → 0; `&lt;` inside a backtick span 0 → 8.

## Scope 1: 55P03 / lock-contention rows

slice22 text on all 9 rows: "Rejected with "…" when PostgreSQL reports a nowait owner-lock contention error (SQLSTATE 55P03) anywhere in the error chain". slice21 text: "… when the sqlstate attribute found on the chained cause of the PostgreSQL error equals 55P03".

Source: `_raise_if_owner_lock_busy` walks `exc.orig` and its `__cause__`/`__context__` chain and raises 409 on `getattr(cause, "sqlstate", None) == "55P03"` (`core/auth/routes.py:433-441`). For login, `_lock_owner(…, wait_seconds=OWNER_LOCK_WAIT_SECONDS)` turns the 409 into 503 "Sign-in is temporarily busy; retry shortly" (`core/auth/routes.py:375-385`).

| Row | In sample | R12 | slice22 | Note |
|---|---|---|---|---|
| BR-GEN-50 | no | C | C | |
| UC-ACC-01 E3 | no | C | C | |
| UC-AUT-01 E4 | no | C | C | |
| UC-AUT-02 E9 | no | C | C | |
| UC-AUT-04 E6 (503 remap) | yes | C | C | the remapped message and the 503 are right (`routes.py:376-385`) |
| UC-AUT-05 E1 | no | C | C | |
| UC-AUT-06 E2 | no | C | C | |
| UC-GOO-02 E1 | no | C | C | |
| UC-OWN-03 E2 | yes | C | C | |
| **Total (9)** | | **9 / 0 / 0** | **9 / 0 / 0** | no class change |

The qualifier "nowait owner-lock" is narrower than the code, which is why these rows stay C and not W. The operative test (SQLSTATE 55P03 anywhere in the chain) is stated exactly. But the same helper also runs after the `NOWAIT` locks on the auth session and on the Google identity (`routes.py:478-486, 573-582, 597-608`). On the waiting paths (login, change password: `wait_seconds > 0`, `routes.py:376, 668`) 55P03 comes from `lock_timeout`, not from NOWAIT. The wording follows the helper's own docstring ("nowait lock contention", `routes.py:434`).

Q-FA-15: no row in scope carries the message alone, so the issue is fixed in the output. But the X9 span path never fired: 0 `sqlstate` spans on 71 pages, and all 9 conditions are model sentences. So the X9 item-1 code is still unproven on live output.

## Scope 2: not-found family

| Row | In sample | slice21 text | slice22 text | Source | R12 | slice22 |
|---|---|---|---|---|---|---|
| BR-GOA-46 | yes | no goal is given and the task is not found among the workspace's tasks that are not deleted | no goal ID is given and no non-deleted task matches the task ID within the workspace | `modules/tasks/public.py:788-802` | C | C (see note) |
| BR-GOA-66 | yes | the task is not found and `not await session.scalar(...)` | no goal locator was found and no non-deleted task with that ID exists in the workspace | `modules/tasks/public.py:525-545` | V (NL16) | **C** |
| BR-GOA-73 | yes | the goal is not found | no goal matching the workspace is found | `modules/goals/public.py:391-401` (`select(Goal)` by id + workspace) | C | C |
| BR-GOA-80 | yes | the task is not found | no live task matching the workspace is found | `modules/tasks/public.py:589-600, 806-816` | C | C |
| F g/t UC-GOA-10 E3 (row 247) | yes | If the task is not found | If no live task matching the workspace is found | `modules/tasks/public.py:673-681` | C | C |
| UC-GOA-01 E7 | yes | the goal is not found | no goal matching the workspace is found | `_lock_goal` | C | C |
| UC-GOA-06 E8 | yes | same | same | `_lock_goal` | C | C |
| UC-GOA-04 E1 | no | same | same | `_lock_goal` | C | C |
| BR-GOO-05 | no | the identity is not found or `identity.owner_id != owner.id` | the Google identity for the subject is absent under row lock, or its owner ID differs from the owner's ID | `core/auth/routes.py:917-920` | C | C |
| BR-GOO-06 | no | the identity is not found | the owner's Google identity is absent under row lock | `core/auth/routes.py:1143-1145` | C | C |
| UC-GOO-02 E8 | no | same as BR-GOO-06 | same as BR-GOO-06 | same | C | C |
| BR-GEN-73 | no | the task is not found or `row.created_at != …` or `row.updated_at != …` | no matching record is found, or the record's created_at differs from the fence's created_at, or … updated_at … | `modules/tasks/public.py:244-256` | C | C |
| BR-GEN-41 | no | the session is missing, belongs to a different owner than the requesting owner, or has expired | the auth session is not found or `auth_session.owner_id != owner_id` or `auth_session.expires_at &lt;= datetime.now(UTC)` | `core/auth/routes.py:487-492` (`select(AuthSession)`) | C | C (presentation worse) |
| UC-ACC-01 E5, UC-AUT-01 E6, UC-AUT-02 E11, UC-AUT-05 E3, UC-AUT-06 E4, UC-GOO-02 E3 | no | as BR-GEN-41 (slice21) | as BR-GEN-41 (slice22) | same | 6 C | 6 C |
| UC-OWN-03 E4 | yes | as BR-GEN-41 (slice21) | as BR-GEN-41 (slice22) | same | C | C |
| BR-GEN-65 | no | the owner is missing, or the owner's account state, password hash, email, default workspace, email verification, or creation time does not match the … tombstone | the owner is not found or `owner.account_state != "disabled"` or `owner.password_hash != ""` or `owner.email is not None` | `core/auth/recovery.py:34-45`: 8 disjuncts (also `default_workspace_id`, `email_verified_at`, `email_verification_source`, `created_at != 1970-01-01`) | C | **V** (4 of 8 live checks dropped; nothing false) |
| Lifecycle Owner, BR-GEN-65 | no | as above | as above | same | C | **V** |
| **Total (22)** | | | | | **21 / 0 / 1** | **20 / 0 / 2** |

Class changes: BR-GOA-66 V→C (Q-FA-14 fixed). BR-GEN-65 on two elements C→V. Of the 22 rows, 8 are in the sample: 7 C → 7 C, and BR-GOA-66 V → C.

The wording on all 22 rows is true where it is stated. No not-found wording is now attached to a column read. The "lost" not-found rows on entity reads (`select(Goal)`, `select(Task)`, the identity rows) are now model sentences of the same meaning, so they lost no fact. X9 predicted that only BR-GOA-66 would change. The others moved through model variance (inferred: no model log is kept).

**BR-GOA-46 (controller note).** `goal_id` is not a request input. It is the task's stored goal link, read by `select(Task.goal_id)` (`modules/tasks/public.py:788-794`). `delete_task` takes no goal ID. So "no goal ID is given" misstates where the value comes from. The whole condition (`goal_id is None and not <live task with this id>`) still reduces to "no live task with this ID in the workspace": a missing task always yields `goal_id is None`, and an unlinked live task passes the second test. The rule as stated therefore never rejects or accepts wrongly. The scoring follows round ten, which kept this exact phrasing at C ("given passed the X6 item-4 check; the effective condition is right", `accuracy-audit-slice-round10.md:134`). Round three scored the same phrasing W (N11). If it were scored W, round thirteen's sample would be W 1. On the same page, UC-GOA-05 E1 and step 2 say it correctly: "when no goal is linked".

**Should FA-RUL-17 have caught it?** Yes, under the spec. FA-RUL-17 rejects a model sentence that says "given/supplied" about an operand not tagged `payload`, and `goal_id` is a `db` read. The implementation cannot catch it. `_says_supplied` (`deepwiki-open/api/services/wiki/understanding/fn_phrase.py:1087-1092`) works at rule level: it rejects only when **no** operand is `payload`, and its own ponytail note says the sentence is accepted once one operand comes from the request. `guard_operands` (`origins.py:276-298`) collects every name in the condition. That includes `task_id`, the function parameter fed from the route path, which is very likely tagged `payload` (inferred, not run). So the "given" is accepted. The gap between the spec and the code is the documented rule-level ceiling. The fix is to tie the check to the operand the "given/supplied" word describes. The cheap version: refuse "given/supplied" when an operand of the same name, or its worded form ("goal id"), is tagged `db`.

## Scope 3: W sweep (6 rules pages, 28 use-case exception/constraint tables)

308 changed rows read. Rows whose meaning moved were checked against the source: BR-GOO-04/05/06/08/12/15/17/18, BR-GOA-30/36/37/38/46/48/52/59/60/66/77/79/92/99, BR-ACC-03/05/07/08/19, BR-AUT-14/16/21/23/25, BR-OWN-09/12, BR-GEN-31/36/41/43/49/57/58/65/67/68/69/70/72/73, and the UC rows that carry them. One new W.

| # | Where | Text | Source | Why W |
|---|---|---|---|---|
| NW2 | `fn-rules--cap-gen.md:83` BR-GEN-70 (outside the sample) | Rejected with "Task export owner, kind or page limit is invalid" when the owner id differs from the actor of the scope, **the record kind is not "goals"**, or the page limit is less than 1 or greater than 100 | The task export checks `record_kind != "tasks"` (`modules/tasks/public.py:154-155`, where this message is raised). The row cites `modules/goals/public.py:173-174`, the goal-export guard (`record_kind != "goals"`, message "Goal export owner, kind or page limit is invalid") | It states a false literal: a task export with kind "tasks" would read as rejected, and one with kind "goals" as accepted. The cause is old: the row already paired the task message with the goal-export citation in slice21. slice21's model hid this behind "the record kind is not the expected kind". slice22's model copied the literal from the cited goal line. So this is model wording on a mis-cited merged rule (same key `export_page.owner_kind_limit` as BR-GEN-68), not X9 code. The twin BR-GEN-67/69 rows are right ("goals" at `goals/public.py:239`, "tasks" at `tasks/public.py:224`) |

Other new losses (not W):

| # | Loss | Where | Source | Cause |
|---|---|---|---|---|
| NL18 | Compound condition cut to 4 of 8 disjuncts | BR-GEN-65 (rules + lifecycle Owner) | `core/auth/recovery.py:35-45` | The code-built part-by-part form (X8/4) replaced the complete model sentence. The cited range holds all 8 parts. Which step dropped the last 4 is **unverified**: `missing_parts` has no cap, so most likely the recorded `condition_text` is cut short |
| NL15 (more) | Step names a message, not a rule | UC-AUT-08 steps 2 and 5 ("does not break this rule: Session not found."), outside the sample | `core/auth/routes.py:1264-1265, 1275-1276` | model / template variance (44 → 48 hits) |
| — | Condition summarised | BR-GEN-58 "the session's captured account identity does not match the account it is bound to" (slice21 listed the four parts), outside the sample | `core/auth/public.py:197-203` | model wording. Drops the type checks and `ids is None`. Nothing false |
| P | `&lt;` shown literally inside a code span | BR-GEN-41 and its 7 UC rows (8 hits) | — | the HTML escape runs before the code span is built. Inside backticks the entity is not decoded, so readers see `&lt;=` |

Checked and true (no W), each with its source: BR-GOA-48 counts current milestones, linked task IDs (including accepted-proposal tasks) and current entities (`goals/public.py:682-691`). BR-GOA-52 `len(locked_goal_ids) > 2` (`goals/public.py:497-498`). BR-GOA-77 / UC-GOA-06 E7 drop "both supplied", which is still C under round eleven's ruling (each list is capped at 100; `goals/schemas.py:92-97`). BR-GOA-99 `goal.milestones or []` (`goals/public.py:714`). BR-ACC-05 `receipt_operation(...) is not None` → 409 `deletion_preview_required` (`core/auth/deletion_routes.py:114-116`). BR-AUT-14 (`routes.py:565-566`). BR-AUT-16 `isinstance(remaining, int) and remaining > 0` (`routes.py:200-205`). BR-AUT-21 `seen = row.last_seen_at or row.created_at` (`dependencies.py:126-130`). BR-GEN-57 `is_instance_operator` (`dependencies.py:104-105`). BR-GEN-72 `per_address > 5 or (action != "login" and global_count > 20)` (`routes.py:167-168`).

## Step 4: estimated totals

Method: start from round twelve (1054 elements: C 810 / W 0 / V 244; old types 760: C 563 / W 0 / V 197). Apply only the class changes of scope-1/2/3 elements that sit in the 18-page sample. Elements outside the sample (BR-GEN-50/41/65/70/73, BR-GOO-*, the UC-ACC/AUT/GOO rows, lifecycle Owner, UC-GOA-04) never entered the totals, so their changes are reported above and not counted. The element count is unchanged.

In-sample changes from the scoped elements: BR-GOA-66 V→C (R goal/task, old type). Everything else in scope that is in the sample keeps its class: UC-OWN-03 E2/E4, UC-AUT-04 E6, BR-GOA-46/73/80, F g/t row 247, UC-GOA-01 E7, UC-GOA-06 E8.

| View | Round 12 (slice21) | Round 13 est. (slice22), strict | Change |
|---|---|---|---|
| **All elements** | 1054: C 810 (76.9%) / W 0 / V 244 (23.1%) | **1054: C 811 (76.9%) / W 0 (0.0%) / V 243 (23.1%)** | C +0.1 |
| **Old element types** | 760: C 563 (74.1%) / W 0 / V 197 (25.9%) | **760: C 564 (74.2%) / W 0 / V 196 (25.8%)** | C +0.1 |

Seen in sample pages but outside the scoped elements, so not in the strict figure. Both are model variance, and both undo round-twelve losses:
- UC-GOA-08 E7 now reads "fails with … "Task not found" when the task cannot be located" (NL17 undone, V→C).
- UC-GOA-05 step 2 now reads "When no goal is linked, the system checks that the task is still a live task … and rejects the request with Task not found if it is not" (NL15 instance undone, V→C).

With these two the estimate is C 813 (77.1%) / W 0 / V 241 (22.9%), and old types 566 (74.5%) / 0 / 194 (25.5%). Accuracy about ±5% (counts by hand; other sample rows were not re-read).

If the new W (NW2, outside the sample) were counted on the all-page sweep, there would be 1 W on 71 pages, from model wording.

## Verdict

**X9 keeps the functional track closed under the brief's test: the 18-page sample stays at W 0. The one new W on the 71 pages (NW2, BR-GEN-70 "record kind is not "goals"" on the task export) comes from model wording on an already mis-cited rule, not from X9 code.**

- Q-FA-14: **fixed**. BR-GOA-66 no longer reads a column (`select(Task.goal_id)`) as "the task is not found" (V→C). No not-found wording sits on a column read anywhere in the 71 pages. Lookups on entities or primary keys keep true wording. Several now carry model words of the same meaning instead of the X8 words.
- Q-FA-15: **fixed in the output, not shown by X9**. All 9 rows with the 55P03 condition carry the condition. The wording is the model's (true; the "nowait owner-lock" qualifier is narrower than the code). The X9 error-code span appeared 0 times, so the item-1 path is still unproven live. X9 concern 1 (the `code` attribute set may be too wide) therefore had no effect on this run.
- New non-W losses: NL18 (BR-GEN-65 cut to 4 of 8 checks, code-built compound) and 2 more NL15 steps (UC-AUT-08). New presentation defect: `&lt;` inside code spans (8).
- Recommended follow-ups:
  1. FA-RUL-17 should be operand-level, not rule-level. That would catch BR-GOA-46's "given".
  2. Prefer the model sentence, or the whole-condition span, over a part-by-part compound whose parts do not cover the cited condition (NL18).
  3. Build code spans from the raw text and escape after (P).
  4. Repair the BR-GEN-70 citation and rule merge (task-export message cited to the goal-export guard).

## What could not be checked

- Rendered UI and runtime behaviour (static reading only). Page citations were not re-checked beyond the rows above.
- No model log is kept, so which texts are model wording and which are code-built is inferred from the form (backtick spans, "the X is not found" joins).
- The operand tag of `task_id` in BR-GOA-46 and the cause of the 4-part cut in BR-GEN-65 are inferred from the code, not from a run.
- Unchanged sample elements keep their round-twelve class. Only the scoped elements were re-scored.
