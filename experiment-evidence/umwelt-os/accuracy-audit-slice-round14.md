# Accuracy audit, round fourteen (slice27 vs slice21/22), closing audit of the functional track

Source of truth: `RadteamBaoDA/Umwelt-OS` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`, HEAD `31d120c`).
Pages: `slice27-functional_pages/` (71 pages, after waves X10, X10b, Z1, Z2, X11), against `slice21-functional_pages/` (round twelve, full sample score) and `slice22-functional_pages/` (round thirteen, scoped).
Audit date: 2026-12-12. Read only. No `.env` read. No page, pipeline file or repo changed. This file is the only output.
Paths are repository-relative (`modules/…`, `core/…`, `apps/web/src/…`).

## Method

- Same 18-page sample, element types, counting units and C / W / V rules as round twelve: F goal/task (`fn-feature--cap-3f0d8680`), F auth (`fn-feature--cap-fc749882`), R goal/task (`fn-rules--cap-3f0d8680`, 105 rules), R auth (28 rules of `fn-rules--cap-fc749882` + BR-GEN-33/34/45/72), UC-GOA-05, 03, 07, 08, 06, 02, 01, UC-OWN-03, UC-AUT-04, lifecycles Task and Goal, tests (task-UC rows of `fn-tests--cap-3f0d8680`).
- Rule ids pair 1:1 with slice21 and slice22 (script: 280 = 280, 0 new, 0 gone). Two citations moved, both on purpose (Z2): BR-GEN-46 (`goals/public.py:247-250` → `tasks/public.py:240-243`) and BR-GEN-70 (`goals/public.py:173-174` → `tasks/public.py:154-155`).
- Full re-score: every sample page was diffed against slice21 (citation links stripped). Every changed, added or removed element was read and judged against the source. Unchanged elements keep their round-twelve class (per-element classes are not on file, as in earlier rounds). Page total = round-twelve total ± class changes.
- W sweep: every rule row (6 rules pages), every changed step, E/C row and lifecycle line of the 19 use-case and lifecycle pages outside the sample, and the prose of all feature pages and the overview were diffed against slice22 and read. Rows whose meaning moved were checked against the source.
- String counts (71 pages, by script): "If the condition is not met" 1 → **0**; "could not be worded" 0 → 0; `&lt;`/`&gt;` inside a code span 8 → **0**; `#n` suffix in any id or Traceability cell **0** (the only `#` hits are CSS colours in mock `<div>`s); `Task_1`/`Task_2` or `Task#` **0**; "does not break this rule: BR-…" 36 steps; "does not break this rule:" without a rule id 10 steps.

## Step 1: page by page

### F goal/task (`fn-feature--cap-3f0d8680`)

| Element | slice21 → slice27 | Class change | Evidence |
|---|---|---|---|
| Prose sentence 1 "helps individual users plan their strategic goals and the tasks that support them" | reworded | C → C | `goals/api.ts:43` "Creates a new strategic goal" |
| **Prose sentence 2 "Users can review plans proposed by AI and accept them, which supports AI-assisted planning"** | new claim | **C → W (NW3)** | No code produces a plan proposal. `modules/goals/tools.py:3-4`: "Plan proposals are not a tool: tasks are only created by the owner accepting a plan in the UI"; the only UI source of a proposal is `apps/web/src/modules/dashboard/gadgets/goals-gadget.tsx:20` "Optional owner-prepared proposal input". The cited line (`goals/api.ts:69`) is `deleteGoal`. Model wording |
| "Who Uses It": "Signed-in user" | removed | −1 element (was C) | — |
| UC table, UC-GOA-06 goal cell | real goal → template "User with workspace write access edit goal (Goal)" | C → V | Q-FA-10 |
| Row 246, UC-GOA-10 E2 (BR-GOA-91) | "If the condition is not met" → "If `ZoneInfo(filter.timezone) raises ZoneInfoNotFoundError or ValueError`" | **V → C** | `modules/tasks/public.py:744-747` (X11 item 2) |
| E1 (BR-GOA-41) "cannot be found within the authenticated owner's scope"; C1 ×2 (BR-GOA-55) "combined exceed 100"; C2 ×2 (BR-GOA-64) "len(task_ids) is greater than 100"; row 245 "a due filter bound" | reworded | C → C | `goals/public.py:733-738`; `goals/schemas.py:131-136`; `tasks/public.py:916-917` (duplicate disjunct dead, round 12); `tasks/schemas.py:162-167` (`due_at_from/to`) |
| UC names "Create goal", "Accept AI-proposed plan"; title "Goal and Task Management" | renamed | presentation (the "AI-proposed" title repeats NW3; titles are not scored) | — |
| Inline UC steps of UC-GOA-09/10/11 that name a message ("does not break this rule: Goal not found." etc., 8 steps) | unchanged | V (unchanged) | X11 item 3 did not reach them (see Step 2) |

Total 184: 141/0/43 → **183: 139/1/43**. Old types 68: 43/0/25 → 68: 43/0/25 (goal cell −1 C, row 246 +1 C; prose and actor list are new types).

### F auth (`fn-feature--cap-fc749882`)

| Element | Change | Class |
|---|---|---|
| Prose "Visitors can sign in with a password or with a Google account. Signing in with a password creates a login session for the user." | rewritten, 2 claims | C ×2 (`core/auth/routes.py:300-400`, `routes.py:698-740`) |
| UC-AUT-06 goal cell | "…so the account records a recent reauthentication" (V, wrong holder) → template "The system updates Login Session." | V → V (now Q-FA-10; the template sentence is true: `routes.py:646`) |
| UC names "Sign in with email and password", "Confirm recent authentication with password", "Check Google sign-in link status" | renamed | presentation (better) |
| New "Open Questions" table (unk-capability_naming-1) | added | not scored (a question, no claim) |

Total **58: 48/0/10** (unchanged). Old types 15: 8/0/7 (unchanged).

### R goal/task (`fn-rules--cap-3f0d8680`, 105)

71 of 105 statements were reworded since slice21. Judged against the source; classes change on two:

| Rule | slice27 text (condition) | Source | Class |
|---|---|---|---|
| BR-GOA-66 | "the goal link locator is missing and the task cannot be found in the current workspace" | `tasks/public.py:525-545` | **V → C** (NL16 gone; already C in round 13) |
| **BR-GOA-79** | "the milestone task links do not match the **live** tasks found for the goal, or any linked task is deleted and not permitted as deleted history" | `tasks/public.py:945-966`: the lookup has no `deleted_at` filter; `set(by_id) != set(task_ids)` compares against live **and** deleted rows | **C → V, borderline W**. Read strictly, the first disjunct rejects a link to a permitted tombstone, which the code accepts. The second disjunct and the message make the intent clear, and slice22 had the same "live tasks found" words, which round 13 checked and passed. Scored V, like UC-AUT-06 in round 12 |
| BR-GOA-46 | "the goal id is missing and the task cannot be found among the workspace's non-deleted tasks" | `tasks/public.py:788-802` (`goal_id` from `select(Task.goal_id)`) | C (the "given" is gone; see wave checks) |
| BR-GOA-30 | prose: "the save is not permitted, a previous submission is still pending, the trimmed title is empty, or a non-empty due instant has no trailing Z or ±HH:MM offset" | `apps/web/src/modules/tasks/task-form.tsx:287` | C (was raw `canSave`) |
| BR-GOA-41 | "cannot be found within the authenticated owner's scope" | `goals/public.py:733-738` | C |
| BR-GOA-51, 52, 64, 65 | `len(goal_ids)` / `len(locked goal ids)` / `len(task_ids)` "is greater than …" | `tasks/public.py:869-870, 916-917`; `goals/public.py:497-498` | C (presentation: code-like) |
| BR-GOA-59 | "proposal_milestone_ids contains repeated values or any item's string form matches the id of an existing goal milestone" | `goals/public.py:930-933` | C |
| BR-GOA-78 | "model_fields_set is a subset of or equal to {"expected_revision"}" | `tasks/schemas.py:70-71` | C |
| BR-GOA-89, 90 | "a due filter bound …"; "the due instant or completion instant …" | `tasks/schemas.py:162-167, 59-64` | C |
| BR-GOA-91 | "when `ZoneInfo(filter.timezone) raises ZoneInfoNotFoundError or ValueError`" | `tasks/public.py:744-747` | C (was "(condition: …)", C) |
| BR-GOA-92 | "the goals found for the requested goal links are not exactly the goals requested" | `goals/public.py:449-450` | C (was raw set test) |
| BR-GOA-93 | "a completion time is supplied for a task whose next status is not 'done'" | `tasks/public.py:628-629` | C |
| BR-GOA-97 | "number of days between two dates, rounded to whole days" (drops "each at midnight UTC") | `apps/web/src/modules/tasks/due-label.ts:13-15` | C (UTC midnight only removes DST hours, which `Math.round` absorbs) |
| BR-GOA-101 | "percentage of milestones marked completed …, rounded to 1 decimal place and scaled by 100" | `goals/public.py:296-302` | C (presentation: "scaled by 100" is redundant after "percentage") |
| BR-GOA-102 | "tasks not marked 'done' come first and 'done' tasks come last" | `task-list.tsx:177` | C (was raw comparator) |
| BR-GOA-43/44/45/75/76/86 | prose instead of raw code | `goals/public.py:440-450, 529-534`; `tasks/public.py:817-828`; `tasks/schemas.py:75-82` | C |
| Field-limit rules BR-GOA-01..29, 105 | unchanged | — | unchanged (V: 04, 10, 11, 14, 18, 19, 21, 22 and the duplicate pairs keep their round-12 class) |

Total **105: 77/0/28** (BR-GOA-66 +1 C, BR-GOA-79 −1 C). Old = all.

### R auth (28 + BR-GEN-33/34/45/72)

| Rule | slice27 | Source | Class |
|---|---|---|---|
| **BR-AUT-13** | "the submitted session id is a prefix of the current session's token hash" | `core/auth/routes.py:1266-1267` (`auth_session.token_hash.startswith(session_id)`) | **V → C** (X11 item 1) |
| BR-AUT-10 | "get active account called with row.owner_id returns None" | `core/auth/dependencies.py:134-140` | C ("active" kept; presentation worse) |
| BR-AUT-19 | "the hash of the submitted CSRF token does not match the stored csrf hash of the auth session" | `dependencies.py:180-185, 210-217` | C |
| BR-AUT-21 | adds "(or since it was created, if it has no last-seen time)" and the setting name | `dependencies.py:123-130` | C (fuller) |
| BR-AUT-22 | "the owner is not found or `not password_matches` or `get_active_account(...) is None`" | `routes.py` login path | C (presentation: part spans) |
| BR-AUT-25 | "the auth session is not found or `row.expires_at <= now`" | `dependencies.py:119-122` | C; `<=` is raw in the span (X10 item 3) |
| BR-AUT-28 | "minimum of 2 raised to (failures minus _LOGIN_FREE_FAILURES) and _LOGIN_MAX_BACKOFF_SECONDS" | `routes.py:225-226` | C |
| BR-AUT-14 | "the raised exception's status_code is not 409 or attempt equals attempts - 1" | `routes.py:565-566` (a re-raise, not a rejection) | V (unchanged cause) |
| BR-AUT-15 | "the existing session token is missing (only when `csrf_is_current`)" | `routes.py:1171-1175` (dead invariant, `RuntimeError`) | V (unchanged) |
| BR-AUT-27 | "the binding is not stored" | — | V (unchanged) |
| BR-AUT-03/06 (duplicates), 07 "must match the required format" | unchanged | — | V (unchanged) |
| BR-AUT-09, 11, 12, 16, 18, 23, 24, 26; BR-GEN-34 ("the CSRF cookie and submitted CSRF token are not valid", `routes.py:315-316`, `_valid_csrf` at `dependencies.py:63-77`), BR-GEN-45 (fuller: `check_csrf`, cookie validation, `csrf_hash` of the token or of ""), BR-GEN-72 | reworded | as cited | C |

Total 32: 25/0/7 → **32: 26/0/6**. Old = all.

### UC-GOA-05 delete task

Step 2 "checks that the task still exists as a live task in the workspace and rejects … 'Task not found'" (was "does not break this rule: Task not found.") **V → C** (`tasks/public.py:788-802`). E1 "If no live task is found in the workspace" C. E2/E4/E5 prose C. Steps 3-7 reworded, C.
Total 47: 37/0/10 → **47: 38/0/9**.

### UC-GOA-03 create task

Steps 2, 3, 4 now "does not break this rule: BR-GOA-74 / BR-GOA-88 / BR-GOA-60: <statement>" (were message only) **3 V → C** (`tasks/schemas.py:18-45`). E1-E5 reworded C; E5 shows the full `get_entity_refs(…) raises LookupError` span (C, long).
Total 45: 39/0/6 → **45: 42/0/3**.

### UC-GOA-07 mark task

Steps 2, 3, 4 name BR-GOA-78 / 90 / 35 with their statements **3 V → C** (`tasks/schemas.py:59-80`). Step 5 "receives and accepts the change request" V (unchanged class, generic). E3, E5, E7 model sentences with conditions (C; the duplicate E5 clause of round 12 is gone). E1, E2, E4, E6, E8, E10, E12-E14, C1 reworded C.
Total 81: 70/0/11 → **81: 73/0/8**.

### UC-GOA-08 update task

Steps 3, 4 name BR-GOA-90 / 35 **2 V → C**; step 2 names BR-GOA-78 (was already C). **E7 "fails with … "Task not found" when the task cannot be located for this account"** (NL17 gone) **V → C** (`tasks/public.py:589-600`). Step 5 "checks the incoming request" V (unchanged).
Total 70: 60/0/10 → **70: 63/0/7**.

### UC-GOA-06 edit goal

| Element | Change | Class |
|---|---|---|
| Goal | real sentence → template "User with workspace write access edit goal (Goal)" | C → V (Q-FA-10) |
| Steps 3, 4 | name BR-GOA-57 / 55 | 2 V → C |
| Step 2 | names BR-GOA-40 (was a plain C sentence) | C |
| **Step 6 "The system recalculates the goal progress."** | was "may recalculate the goal progress when the edit affects progress" | **C → V** (qualifier lost: with `manual_progress` the progress is set from the payload, not recalculated, `goals/public.py:710-714`) |
| E11 (BR-GOA-79) | "do not match the live tasks found …" | C → V, borderline W (see R goal/task) |
| E1-E10, E12, E13, C1 | reworded | C |

Total 57: 50/0/7 → **57: 49/0/8**.

### UC-GOA-02 create goal

Steps 3, 4 name BR-GOA-55 / 54 **2 V → C**. Step 5 "receives and validates the create goal request" V (unchanged). Goal still template V. E1, E2, E4, E5, C1 reworded C.
Total 39: 29/0/10 → **39: 31/0/8**.

### UC-GOA-01 accept plan

Steps 2, 3, 4 name BR-GOA-82 / 58 / 81 **3 V → C**. **Step 5 "checks that the due time … includes a timezone offset and that the request contains at most 100 unique entity IDs"** (was "validates the request") **V → C** (`goals/schemas.py:141-152, 185-197`). E1-E16, E18, C1 reworded C. E17 pre-empted note V (unchanged). Goal still template V. Title "Accept AI-proposed plan" repeats NW3 (presentation, not scored).
Total 86: 65/0/21 → **86: 69/0/17**.

### UC-OWN-03 change password

| Element | Change | Class |
|---|---|---|
| Goal | real sentence → template "User with account write access change password (Account Owner)" | C → V (Q-FA-10) |
| Step 5 "checks the current password and rejects the request with Password is incorrect if it does not match" | NL15 gone | V → C (`routes.py:670-671`) |
| Step 6 "checks that the new password differs from the current password and rejects the request if it does not" | was message only | V → C (`routes.py:672-675`) |
| Step 7 "creates or deletes Login Sessions and updates the Account Owner with the new password" | clearer | C |
| E2 (55P03), E3, E4, E5 ("no active account for this request"), E6, E8, E9 | reworded | C (E5 is the same standard as BR-AUT-10 in round 12) |

Total 53: 48/0/5 → **53: 49/0/4**.

### UC-AUT-04 login

Steps 4, 5 name BR-GEN-33 / 34 **2 V → C** (`routes.py:311-316`). Step 3 "validates the request" (generic, unchanged class). E7 now explicit "longer than 320 characters, does not contain exactly one @ symbol, or contains whitespace" (C). E6 55P03 code-style sentence C.
Total 51: 42/0/9 → **51: 44/0/7**.

### Lifecycles and tests

Lifecycle Task: BR-GOA-93/96 reworded, **13: 10/0/3** (unchanged). Lifecycle Goal: BR-GOA-94/95 reworded, **7: 7/0/0** (unchanged). No `Task_1/_2` page; one `fn-lifecycle--Task.md`.
Tests: only headings changed. **126: 62/0/64** (unchanged).

## Step 2: totals

| Page | Round 12 (slice21) | Round 14 (slice27) |
|---|---|---|
| F: goal/task | 184: 141/0/43 | 183: 139/1/43 |
| F: auth | 58: 48/0/10 | 58: 48/0/10 |
| R: goal/task | 105: 77/0/28 | 105: 77/0/28 |
| R: auth (28 + 4 GEN) | 32: 25/0/7 | 32: 26/0/6 |
| Delete task UC-GOA-05 | 47: 37/0/10 | 47: 38/0/9 |
| Create task UC-GOA-03 | 45: 39/0/6 | 45: 42/0/3 |
| Mark task UC-GOA-07 | 81: 70/0/11 | 81: 73/0/8 |
| Update task UC-GOA-08 | 70: 60/0/10 | 70: 63/0/7 |
| Edit goal UC-GOA-06 | 57: 50/0/7 | 57: 49/0/8 |
| Create goal UC-GOA-02 | 39: 29/0/10 | 39: 31/0/8 |
| Accept UC-GOA-01 | 86: 65/0/21 | 86: 69/0/17 |
| Change password UC-OWN-03 | 53: 48/0/5 | 53: 49/0/4 |
| Login UC-AUT-04 | 51: 42/0/9 | 51: 44/0/7 |
| Lifecycle Task | 13: 10/0/3 | 13: 10/0/3 |
| Lifecycle Goal | 7: 7/0/0 | 7: 7/0/0 |
| Tests (task-UC rows) | 126: 62/0/64 | 126: 62/0/64 |

| View | Round 12 (slice21) | Round 13 est. (slice22) | **Round 14 (slice27)** | vs round 12 |
|---|---|---|---|---|
| **All elements** | 1054: C 810 (76.9%) / W 0 / V 244 (23.1%) | 1054: C 813 (77.1%) / W 0 / V 241 (22.9%) | **1053: C 827 (78.5%) / W 1 (0.1%) / V 225 (21.4%)** | C +1.6, W +0.1, V −1.7 |
| All, without tests | 928: 748 (80.6%) / 0 / 180 (19.4%) | — | 927: 765 (82.5%) / 1 (0.1%) / 161 (17.4%) | C +1.9 |
| **Old element types** | 760: C 563 (74.1%) / W 0 / V 197 (25.9%) | 760: 566 (74.5%) / 0 / 194 (25.5%) | **760: C 582 (76.6%) / W 0 / V 178 (23.4%)** | C +2.5, V −2.5 |
| Old types, without tests | 634: 501 (79.0%) / 0 / 133 (21.0%) | — | 634: 520 (82.0%) / 0 / 114 (18.0%) | C +3.0 |

Class changes since round 12: **V→C 25** (BR-GOA-66, BR-AUT-13, F row 246; UC-GOA-05 step 2; UC-GOA-03 steps 2-4; UC-GOA-07 steps 2-4; UC-GOA-08 steps 3-4 and E7; UC-GOA-06 steps 3-4; UC-GOA-02 steps 3-4; UC-GOA-01 steps 2-5; UC-OWN-03 steps 5-6; UC-AUT-04 steps 4-5). **C→V 6** (three goals back to template: F cell UC-GOA-06, UC-GOA-06, UC-OWN-03; BR-GOA-79 and UC-GOA-06 E11; UC-GOA-06 step 6). **C→W 1** (F prose, NW3). **Removed 1** (actor "Signed-in user", C). Check: C 810 + 25 − 6 − 1 − 1 = 827; V 244 − 25 + 6 = 225; W 0 + 1 = 1; n 1054 − 1 = 1053.
Of the 25 V→C, 20 are use-case steps that now name a rule and its condition (X11 item 3 shape, or model sentences of the same content), 2 are X11 conditions (BR-AUT-13, row 246), 1 is X9/X10 (BR-GOA-66), 2 are model variance (UC-GOA-08 E7, UC-GOA-05 step 2, both seen in round 13).
If the borderline BR-GOA-79 pair is scored W, the sample is W 3 (0.3%), V 223.

## Step 3: wave checks

| Wave / item | Check | Class | Evidence |
|---|---|---|---|
| X10/X10b 1 | per-operand "given": BR-GOA-46 no longer says "given"; the 7 rules on 71 pages that say "given/supplied" (BR-GOA-93, 98, 103, BR-OWN-12, BR-ACC-17, BR-AUT-17, BR-GEN-45) all describe request values | **C** | BR-GOA-46 `tasks/public.py:788-802`; e.g. BR-AUT-17 `session_id` path value `routes.py:1264` |
| X10 2 | fuller stated condition (BR-GEN-65) | **V** | Still 4 of 8 disjuncts on the rules page and on lifecycle Owner: "the owner is not found or `owner.account_state != "disabled"` or `owner.password_hash != ""` or `owner.email is not None`"; `core/auth/recovery.py:35-45` also tests `default_workspace_id`, `email_verified_at`, `email_verification_source`, `created_at`. FA-RUL-23 / AC-170 not met in live output. Nothing false |
| X10 3 / FA-RUL-24 | code spans raw inside | **C** | 0 `&lt;` in spans (was 8); BR-AUT-25 shows `row.expires_at <= now` |
| X10 4 + X10b 1 | validation keys include the message: export guards split, each with its own message and literal | **C** | BR-GEN-67 "goals" `goals/public.py:239`; BR-GEN-68 "goals" `goals/public.py:173-174`; BR-GEN-69 "tasks" `tasks/public.py:224`; BR-GEN-70 "tasks" `tasks/public.py:154-155`. NW2 of round 13 fixed |
| Z1 1 | no `#n` in ids or Traceability | **C** | 0 hits outside CSS colours |
| Z1 1 | `Task` entity not split | **C** | one `fn-lifecycle--Task.md`, no `Task_1/_2`, no `Task#` |
| Z2 1 | guards with differing condition/message get distinct ids | **C** | BR-GEN-46 (task count, `tasks/public.py:240-243`) vs BR-GEN-63 (goal count, `goals/public.py:247-250`); BR-GEN-68 vs 70. Multi-file rules left merged (BR-GOA-34, 54, BR-GEN-19/32/33/52/53/76…) carry the same message and condition |
| Z2 1 | BR-GEN-68 and BR-GEN-70 cite the right file in the row and in Traceability | **C** | `fn-rules--cap-gen.md:81, 83, 174, 176` |
| Z2 2 | BR-GOA-46 statement true | **C** | "the goal id is missing and the task cannot be found among the workspace's non-deleted tasks"; the whole condition reduces to "no live task with this id" (round 13) |
| (Z) | BR-GEN-50 keeps the 55P03 condition | **C** | `getattr(cause, "sqlstate", None) equals "55P03" … starting from exc.orig` (`routes.py:433-441`); all 9 rows carry 55P03 (BR-GEN-50, UC-ACC-01, AUT-01, 02, 04, 05, 06, GOO-02, OWN-03); 0 rows with the message alone |
| X11 1 | BR-AUT-13 keeps "token hash" | **C** | `routes.py:1266` |
| X11 1 | BR-AUT-10 keeps "active" | **C** | `dependencies.py:134-140` (wording "get active account called with row.owner_id returns None" is code-like) |
| X11 2 | BR-GOA-91 shows the try/except-raises condition; 0 "If the condition is not met" | **C** | rules page and F row 246; `tasks/public.py:744-747` |
| X11 3 | UC-AUT-08 step 2 | **C** | "checks that the session identifier is exactly 16 characters long and rejects it with … "Session not found"" (`routes.py:1264-1265`; model sentence) |
| X11 3 | UC-AUT-08 step 5 | **C** | names BR-AUT-18 and its statement (`routes.py:1275-1276`) |
| X11 3 | the 36 steps with a rule id | **36 C** | script: every step's text equals its rule's statement on the rules page; all those rules are C (incl. outside the sample: BR-ACC-08/13/17, BR-AUT-08/20/21/25/26, BR-GEN-42/62, BR-OWN-09/11). None became wrong |
| X11 3 | the 10 steps without a rule id | **10 V** | message only: F goal/task inline UC-GOA-09/10/11 (8: "A goal may contain at most 100 …" ×2, "Goal not found.", "Linked task lookup requires at most 100 unique IDs." ×2, "Invalid task filters.", "timezone must be a valid IANA timezone.", "Task not found."), UC-ACC-04 step 3 (three messages joined), UC-AUT-01 step 6 ("The request could not be completed."). None false |
| — | UC-AUT-08 step 3 (model sentence next to the touched steps) | V | "does not match the start of the caller's current session": the "token hash" qualifier that X11 restored on BR-AUT-13 is missing here (`routes.py:1266`) |

Counts: 15 named checks: **C 14 / W 0 / V 1** (BR-GEN-65). Touched steps: **46: C 36 / W 0 / V 10**.

## Step 4: W sweep (71 pages)

Round 12 had 0 W; round 13 had 1 outside the sample (NW2, now fixed).

| # | Where | Text | Source | Why W |
|---|---|---|---|---|
| **NW3** | F goal/task prose (sample), also `fn-overview.md` (system prose and capability row "Users can review AI-proposed plans and accept them") and the UC-GOA-01 title/label "Accept AI-proposed plan" | "Users can review plans proposed by AI and accept them, which supports AI-assisted planning alongside manual planning." | `modules/goals/tools.py:3-4` "Plan proposals are not a tool: tasks are only created by the owner accepting a plan in the UI or by an individually approved `tasks.create` call"; `goals-gadget.tsx:20` "Optional owner-prepared proposal input"; the goals gadget is mounted without a proposal (`widget-registry.tsx:54`); no backend code builds a `PlanProposal`. The cited line `goals/api.ts:69` is `deleteGoal` | States an origin of proposals that the source contradicts. Model wording (capability prose), not wave code |
| **NW4** | `fn-uc--UC-ACC-04.md` step 2 and its postcondition line (outside the sample) | "The system deletes the Account Deletion Request record for the operation being processed." | `core/auth/deletion_worker.py:172-184`: the sweep deletes up to 100 operations with `status == "succeeded"` and `expires_at <= now`; the operations it processes are kept and end as `succeeded` / `complete` (`deletion_worker.py:50-56`) | Names the wrong records. slice21/26 said only "deletes the Account Deletion Request" (true but vague); slice22 "removes an Account Deletion Request that is no longer needed" (true). Model wording |

Borderline, scored V: BR-GOA-79 and UC-GOA-06 E11 "do not match the live tasks found for the goal" (see R goal/task). Same words as slice22.

Checked and true (rules whose meaning moved since slice22, outside the sample): BR-GOO-04/05/06/11/12/17/18/19 (`routes.py:917-920, 1054-1062, 1143-1145`), BR-OWN-07..12, BR-ACC-03..19 (incl. BR-ACC-11 now "deletion status response" `account/deletion-api.ts:19`; BR-ACC-15 `0 <= index <= len(order)` `deletion_cleanup.py:127`; BR-ACC-16 `deletion_auxiliary.py:80`; BR-ACC-19 `status != "running"` `deletion_worker.py:113-119`), BR-ACC-26, BR-GEN-30..80 (BR-GEN-35 `public.py:68`, 36 `public.py:270-279`, 46/63 split, 58 `public.py:190-203`, 73 `tasks/public.py:244-256`). UC rows and steps outside the sample: UC-ACC-01 steps 5-8 (`deletion_routes.py:112-133`), UC-AUT-05, UC-AUT-06, UC-GOA-04 steps 2-4 and E2, UC-GOO-02, UC-OWN-01, lifecycles AccountDeletionOperation phase/status (`deletion_cleanup.py:202-232`, `deletion_models.py:20`) and Owner. Feature prose of caps 0a5fe730, 9056fbe1, b5c9ffed, d0941e68, e4115d2f, gen (change-password confirmation `change-password-dialog.tsx:122-130`).
Not W but noted: BR-GEN-39 "the owner's last password check" — the timestamp is on the login session (`routes.py:425-430`; docstring "owner password check"), same holder looseness as round 12's UC-AUT-06 (V). UC-AUT-02 actor "Signed-in user" for a start route that also serves anonymous login/invitation (`routes.py:717-733`) — unchanged since slice22, actor derivation.

## Step 5: remaining V in the sample (225), by cause

| Cause | Count (approx.) | Code rule could fix? |
|---|---|---|
| Test rows: scenario "Exception En: guard", main flow "the postconditions hold", no condition | 64 | **Yes**: copy the E-row condition into the scenario and list the postconditions; both are already on the UC page |
| Template goals (Q-FA-10): all 9 sample UC goals and 19 F table goal cells are templates (run report `goal_reasons`: every write UC fell back) | ~28 | No sound rule (model output); a check can only flag and re-ask. Worse than round 12 (3 real goals fell back) |
| Steps that name a message, not a rule (X11 item 3 did not reach them: inline F-page UCs, multi-rule steps) | ~10 in sample (8 F g/t) | **Yes**: apply the X11 step text to every template step that maps to one rule; for a multi-rule step, list each rule |
| Generic steps ("checks the incoming request", "validates the request") | ~6 | Partly: replace with the rule list of the validator (as UC-GOA-01 step 5 now does) |
| Vague field-limit rules ("has a value limit", "must pass its custom check", "Due instant offset required", message-only BR-GOA-11/18, BR-AUT-03/06/07) and duplicate pairs | ~12 | **Yes**: emit the bound from the Field/validator (`le=`, `max_length=`, regex) instead of "has a value limit" |
| Qualifier losses (Q-FA-11): BR-GOA-79 / UC-GOA-06 E11 ("live"), UC-GOA-06 step 6 (manual progress), and older ones | ~5 | No sound rule for model wording; X11's `_drops_qualifier` covers only `<stem>_<qualifier>` attribute names |
| Non-rejections and dead invariants worded as rejections (BR-AUT-14 re-raise, BR-AUT-15, BR-AUT-27) | 3 | **Yes**: classify re-raise and `RuntimeError("invariant violated…")` sites as internal, not as business rules |
| Pre-empted / unknown forms (UC-GOA-01 E17 "Normally pre-empted by E9", F mock spans) | rest of F g/t (~20) and UC-GOA-01 | Partly (FA-UC-34 dominance); mock cells are presentation |

## Verdict

**Sample of 1,053 elements: C 78.5% / W 0.1% (1) / V 21.4%; old types 76.6 / 0 / 23.4. Best C and lowest V of the series (round 12: 76.9 / 0 / 23.1).**

- **W: 1 in the sample, 2 on 71 pages, both model wording, none from wave code.** NW3 (F goal/task prose "plans proposed by AI", contradicted by `goals/tools.py:3-4` and `goals-gadget.tsx:20`) and NW4 (UC-ACC-04 step 2 "deletes … the operation being processed", `deletion_worker.py:172-184`). Borderline BR-GOA-79 "live tasks found" is scored V.
- **V not worse than round 12**: 225 vs 244 (21.4% vs 23.1%); old types 23.4% vs 25.9%. The gain comes from use-case steps that now name the rule and its condition (20 V→C). Template goals got worse (3 more).
- **X11 items fixed**: BR-AUT-13 and BR-AUT-10 keep their qualifier; BR-GOA-91 shows the try/except condition everywhere (0 "If the condition is not met"); UC-AUT-08 steps 2 and 5 are right; all 36 rule-id steps match their (correct) rules; the 10 without an id name a message only (V, none false).
- **X10/X10b/Z1/Z2 checks pass except BR-GEN-65** (still 4 of 8 checks; FA-RUL-23 not shown in live output). NW2 of round 13 fixed; no `#n`, no `Task` split, no `&lt;` in spans, distinct ids for the export and snapshot guards with correct citations.
- Functional track: closes under the brief's test "W 0 or only model wording". Two model-wording W remain (NW3, NW4) with no code rule behind them; a capability-prose claim check (every claim must be supported by its cited lines) would have caught NW3, whose citation is `deleteGoal`.

## What could not be checked

- Rendered UI and runtime behaviour (static reading only). Page citations were not re-checked beyond the rows above.
- Unchanged sample elements keep their round-twelve class; counts are by hand (about ±5%). Which round-12 V were "message-only steps" is inferred from the round-12 rule (a step that names a message, not a rule = V).
- No model log is kept: code-built vs model wording is inferred from the form (`BR-xxx: Rejected with …` steps, backtick spans).
- Whether a product document outside the source intends AI-made plan proposals was not searched beyond `docs/` greps; the score of NW3 rests on the source code and its comments.
