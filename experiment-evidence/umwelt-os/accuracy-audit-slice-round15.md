# Accuracy audit, round fifteen (slice28 vs slice27), closing audit of the functional track

Source of truth: the test repository, a web application (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`, HEAD `31d120c`).
Pages: `slice28-functional_pages/` (71 pages, after wave X12), against `slice27-functional_pages/` (round fourteen).
Audit date: 2026-12-12. Read only. No `.env` read. No page, pipeline file or repo changed. This file is the only output.
Paths are repository-relative (`modules/…`, `core/…`, `apps/web/src/…`). Pipeline paths are relative to `deepwiki-open/api/services/wiki/understanding/`.

## Method

- Same 18-page sample, element types, counting units and C / W / V rules as rounds twelve and fourteen (see `accuracy-audit-slice-round14.md`, Method).
- Full re-score: every sample page was diffed against slice27 with citation links stripped (script). Every changed, added or removed element was read and judged against the source. Unchanged elements keep their round-fourteen class. Page total = round-fourteen total ± class changes.
- W sweep: every changed element of the 53 non-sample pages that differ from slice27 (the 15 `page-N.md` design pages and `fn-tests--cap-d0941e68` are byte-identical) was read; rows whose meaning moved were checked against the source.
- String counts (71 pages, script; slice27 in brackets): "AI-proposed" **0** (6); "proposed by AI" **0** (2); "AI-assisted" **0** (1); "(title)" 5 (7) and "(state)" 5 (7), all of them the i18n label "Mark {title} {state}" (see X12 checks); "If the condition is not met" 0 (0); "could not be worded" 0 (0); `&lt;` 2 (2), both in one non-code table cell of F goal/task row 350 (`between 0 &lt;= position &lt; 100`, outside a code span, unchanged); "Goal Goal" 0; "does not break this rule: BR-" 39 steps (36); "does not break this rule:" 49 (46).
- Run facts (run report): 186 s, 71 pages, 32 use cases, `goal_reasons` 9 (2 `generic_actor`, 5 `slot_check`, 2 `conditional_effect_entity`), `goal_refused` 9, `rule_repairs` 40 (35 ok), `removed_sentences` 12.

## Step 1: page by page

### F goal/task (`fn-feature--cap-3f0d8680`)

| Element | slice27 → slice28 | Class change | Evidence |
|---|---|---|---|
| Prose sentence 1 "Owners can create, update, view, and delete both." | new sentence; the sentence that named goals and tasks is gone, so "both" has no antecedent | **C → V** | true (`goals/api.ts`, `tasks/api.ts` create/update/get/delete), but the reader cannot tell what "both" is; one of the 12 `removed_sentences` left it dangling (inferred) |
| **Prose sentence 2 "- Owners create a new goal with valid milestones, linked entities, and calculated progress."** | replaces NW3 "plans proposed by AI … AI-assisted planning" | **W → C** (NW3 gone) | `goals/public.py` create path: milestone/entity checks, `_calculate_progress` (`goals/public.py:296-302`). Presentation: a stray "- " inside the paragraph |
| "Who Uses It": "Signed-in user" | re-added (removed in round 14) | +1 element, C (round-12 class) | — |
| UC table goal cells UC-GOA-04, 05, 02, 03 | template → model goal | **4 V → C** | 04 "only when the goal exists, is at the expected revision, and has not exhausted its revision counter" `goals/public.py:806-820`; 05 "no longer appears in live views while its history is kept" (soft delete, `deleted_at` filters, `tasks/public.py:788-816`); 02 and 03 see the UC pages |
| UC-GOA-06 goal cell "A workspace the user updates an existing goal's details …" | template → model goal, garbled | V → V | content true (`goals/public.py:640-716`); grammar broken by X12-2 `neutral_actor` (see X12 checks) |
| UC-GOA-07, 08, 01 goal cells "The system updates Task./Goal." | 07 was "… mark (title) (state) (Task)"; 08, 01 template | V → V | Q-FA-10 fallbacks (`conditional_effect_entity` ×2, `slot_check`) |
| E1 row 120 (BR-GOA-41) "the goal lookup selecting the Goal whose id equals goal_id and whose workspace_id equals scope.workspace_id returns None" | reworded, code-like | C → C | `goals/public.py:733-738` |
| C1 ×2 (BR-GOA-55) "milestones, distinct linked tasks and entity references together total more than 100" | reworded, fuller ("distinct") | C → C | `goals/schemas.py:133-134` (a set of task ids) |
| C2 ×2 (BR-GOA-64) "the lookup requests more than 100 linked task IDs" | reworded | C → C | `tasks/public.py:916-917` |
| E1 row 245 (BR-GOA-89) `value is not None and (value.tzinfo is None or value.utcoffset() is None)` | prose → raw span | C → C (presentation worse) | `tasks/schemas.py:166-167` |
| **E3 row 247 (BR-GOA-80), view-task flow: "If no live task is found in the workspace under a row lock"** | was "the task is not found" | **C → W (NW5, borderline)** | the row cites `tasks/public.py:680-681` = `get_task`, a plain `select` with no `with_for_update` (`tasks/public.py:668-681`). The rule's new words are true for its two cited sites (`tasks/public.py:589-600` and `:806-816`, both `with_for_update`), but BR-GOA-80 is merged over three sites and the words were reused on the unlocked one |
| UC names, button label "Update a task", heading case | renamed | presentation | — |
| Mock label "Mark (title) (state)" (row 317, mock `<div>` line 310), trigger cell row 67 | unchanged | C (unchanged) | the label is the i18n template `"toggleTask": "Mark {title} {state}"` (`apps/web/locales/en-us/taskGoal.json:79`, `task-list.tsx:186`); see X12 checks |

Total 183: 139/1/43 → **184: 143/1/40** (C −1 +1 +1 +4 −1; W −1 +1; V +1 −4; n +1). Old types 68: 43/0/25 → **68: 46/1/21** (cells +4 C; E3 C → W).

### F auth (`fn-feature--cap-fc749882`)

| Element | Change | Class |
|---|---|---|
| Prose "Visitors can sign in with a login identifier and password, or with Google." | reworded | C (`routes.py:294-330`, `routes.py:698-740`) |
| Prose "Password sign-in creates a login session only after origin checks, request-forgery protection, attempt limits, and credential checks all pass." | fuller | C (`routes.py:311-330`, docstring "Origin and anonymous CSRF precede bounded rate admission, which precedes credentials") |
| Goal cells UC-AUT-03, 02, 04, 06 | template → model goal | **4 V → C** (`routes.py:617-627` session check before `linked`; `routes.py:716-740` configuration/origin/CSRF/session; `routes.py:311-330`; `routes.py:630-646` `reauthenticated_at`) |
| Goal cells UC-AUT-08, 01, 05 | template, unchanged | V |
| UC names "GET /api/v1/auth/session Login Session", "POST /api/v1/auth/login Login Session" | model title refused, route + entity fallback | presentation (worse; titles not scored) |
| "Open Questions" table | removed | not scored |

Total 58: 48/0/10 → **58: 52/0/6**. Old types 15: 8/0/7 → **15: 12/0/3**.

### R goal/task (`fn-rules--cap-3f0d8680`, 105)

64 of 105 statements were reworded since slice27 (ids pair 1:1, 0 new, 0 gone). Judged against the source; one class changes:

| Rule | slice28 text (condition) | Source | Class |
|---|---|---|---|
| **BR-GOA-79** | "the linked tasks found do not match the requested task list, or a deleted task is included that is not allowed as existing history for this goal" | `tasks/public.py:949-966`: lookup by id, workspace and goal with no `deleted_at` filter; `set(by_id) != set(task_ids)` or a deleted row not in `allow_deleted_ids` | **V → C** (the "live" of round 14 is gone; borderline pair closed) |
| BR-GOA-80 | "no live task is found in the workspace under a row lock" | cited sites `tasks/public.py:589-600`, `:806-816` both `with_for_update` | C (true for the cited sites; the reuse on the F page is NW5) |
| BR-GOA-97 | "each read at midnight UTC and divided by the length of one day in milliseconds, then rounded to the nearest whole number" | `due-label.ts:13-15` | C (fuller) |
| BR-GOA-99 | "Goal progress is recalculated from the goal's milestone list." | `goals/public.py:713-714` (`else` branch of `manual_progress`) | C (unchanged class; drops "or from an empty list") |
| BR-GOA-101 | "percentage of milestones marked completed, rounded to 1 decimal place" | `goals/public.py:296-302` | C (the redundant "scaled by 100" is gone) |
| BR-GOA-41, 42, 43, 44, 45, 92 | code-like: "the goal lookup … returns None", "goal.revision is not equal to expected_revision", "goal.revision is greater than or equal to MAX_REVISION", "the set of row ids from the locked query rows is not equal to set(goal_ids)" | `goals/public.py:412-421, 733-738, 809-820, 449-450, 1026-1031` | C (presentation worse: identifiers in prose) |
| BR-GOA-93, 94 | "includes completed_at with a value that is not null and the next status is not "done""; "includes status and its value is null" | `tasks/public.py:628-629`; `goals/public.py:671-672` | C |
| BR-GOA-48 | "current milestones, linked task IDs and current entities is over 100" | `goals/public.py:684-691` | C |
| BR-GOA-63, 64, 65 | "the goal links more than 100 tasks"; "the lookup requests more than 100 linked task IDs"; "the accepted task manifest lists more than 100 task IDs" | `tasks/public.py:943-944, 916-917, 869-870` | C (63: duplicates disjunct still unstated, as before) |
| BR-GOA-30..38, 46, 47, 50..59, 62, 66, 67, 70..78, 81, 82, 86..90, 95, 96, 98, 100, 102..104 | reworded, same meaning | as cited | unchanged class |

Total 105: 77/0/28 → **105: 78/0/27**. Old = all.

### R auth (28 + BR-GEN-33/34/45/72)

| Rule | slice28 | Source | Class |
|---|---|---|---|
| **BR-AUT-08** | "when "Google sign-in is not configured" applies to the settings" | `routes.py:716-717`, `_google_configured` = client id and client secret both set (`routes.py:420-422`) | **C → V**: circular, repeats the message instead of the condition (was the raw call `not _google_configured(settings)`). Propagates to UC-AUT-02 step 4 and E1 |
| **BR-AUT-10** | "no account is found for the session owner" | `dependencies.py:134-140` → `get_active_account` returns `None` for a disabled or incomplete account, or account ≠ 1 without the rollout flag (`auth/public.py:57-80`) | **C → V**: the "active" qualifier X11 restored is lost again (Q-FA-11) |
| **BR-GEN-45** | "Rejected with "CSRF token is invalid"" (no condition) | `routes.py:533-541`: `check_csrf` and (cookie invalid or `csrf_hash` ≠ hash of the token or of "") | **C → V**: the only rule row on 71 pages with a message and no condition (slice27: 0). Propagates to 6 E rows (UC-ACC-01 E7, UC-AUT-02 E13, UC-AUT-05 E5, UC-AUT-06 E6, UC-GOO-02 E5, UC-OWN-03 E6). Cause not on file (no model log); 5 of 40 rule repairs failed in this run |
| BR-AUT-13 | "the token hash of the auth session starts with the session id in the request" | `routes.py:1266-1267` | C (X11 qualifier kept) |
| BR-AUT-21 | "time since the session was last seen is longer than the configured idle hours" | `dependencies.py:123-130` (`seen = last_seen_at or created_at`) | C (drops the "or since it was created" of round 14) |
| BR-AUT-22 | "the owner is missing, the entered password does not match, or the owner account is not active" | `routes.py:392-402` | C (3/3 parts, prose) |
| BR-AUT-28 | "doubling with each failure beyond the free failures and capped at the maximum backoff seconds" | `routes.py:225-226` | C |
| BR-AUT-14, 15, 27 | "the error is not a conflict (409), or the final attempt has been reached"; "no existing CSRF token is available"; "the binding proof is not stored" | `routes.py:565-566` (re-raise); `routes.py:1171-1175` (dead invariant; "CSRF token" is now the right name for `existing_token`); `routes.py:763-764` | V (unchanged causes) |
| BR-AUT-09, 11, 12, 16..20, 23; BR-GEN-33 "the request origin is not allowed"; BR-GEN-34 "the CSRF token does not validate against the request cookie"; BR-GEN-72 (prose) | reworded | as cited | C |
| BR-AUT-03/06/07 | unchanged | — | V |

Total 32: 26/0/6 → **32: 23/0/9**. Old = all.

### UC-GOA-05 delete task

| Element | Change | Class |
|---|---|---|
| Goal "Let the user remove a task so it no longer appears in live views while its history is kept." | template → model | **V → C** (`tasks/public.py:829-832`: "deleted_at hides it from live views", status/completed_at kept) |
| **Step 2 "checks that the request does not break this rule: Task not found."** | was the model sentence "checks that the task still exists as a live task …" (C in round 14) | **C → V** (message only, no rule id: the step maps to two rules, BR-GOA-46 and 80) |
| Step 4 "stops with a Task not found outcome if the task cannot be loaded as a live task" | reworded | C (`tasks/public.py:806-816`) |
| Step 5 names BR-GOA-85 with its statement | was a model sentence | C (`tasks/public.py:817-822`) |
| Step 6 / postcondition "setting its deleted at time to the current time and increasing its revision by one, keeping its status and completion history" | fuller | C (`tasks/public.py:829-832`) |
| E1 "If no goal is given and no live task matches the task in the workspace" | reworded | C (same standard as round 13 BR-GOA-46: "given" misplaces the source of `goal_id`, read by `select(Task.goal_id)`; the whole condition still reduces to "no live task") |
| E2 (BR-GOA-92) code-like "the set of row ids from the locked query rows is not equal to set(goal_ids)"; E4, E5 | reworded | C |

Total 47: 38/0/9 → **47: 38/0/9**.

### UC-GOA-03 create task

Goal "The user creates a task from the task form, with its deadline, goal link, and entity links validated before the task is saved." **V → C** (`tasks/schemas.py:18-45`, `goals/public.py:412-421, 436-450`). Steps 2, 3 keep BR-GOA-74 / 88 with the new statements (C). Step 5 "checks that the exact due date-time includes a time zone offset and that the linked entities are unique and number no more than 100" C. E1, E2, E4, E6 reworded (E6 code-like) C.
Total 45: 42/0/3 → **45: 43/0/2**.

### UC-GOA-07 mark task

Goal "The system updates Task." (was "User with workspace write access mark (title) (state) (Task)") **V → V**: the placeholder is gone (X12-2), still a template (`conditional_effect_entity`). Step 2 is now a model sentence without the rule id but with its condition ("contains at least one change besides the expected revision") C (`tasks/schemas.py:70-71`). Step 5 "checks the request" V (unchanged). Steps 7-9 shorter ("recalculates task completed at", "updates the task", "calculates the goal progress") C. E1-E8, E11, E13, E14, C1 reworded C.
Total **81: 73/0/8** (unchanged).

### UC-GOA-08 update task

Goal "The system updates Task." V (unchanged, `conditional_effect_entity`). Steps 2-4 keep BR-GOA-78 / 90 / 35 with the new statements C. Step 5 "checks the update request" V (unchanged). E7 "fails with 'Task not found' when the task cannot be located for this owner" C (`tasks/public.py:537-544`). E1-E6, E8, E11, E13, E14, C1 reworded C. Step 1 "A User with workspace write access submits …" (capital "User", presentation).
Total **70: 63/0/7** (unchanged).

### UC-GOA-06 edit goal (now "Update goal")

| Element | Change | Class |
|---|---|---|
| Goal "A workspace the user updates an existing goal's details, milestones, and linked entities after the changes pass validation." | template → model goal, garbled by X12-2 | V → V (content true, `goals/public.py:640-716`; grammar broken, see X12 checks) |
| **E11 (BR-GOA-79)** | "the linked tasks found do not match the requested task list …" | **V → C** (`tasks/public.py:949-966`) |
| Step 6 "The system recalculates the goal progress." | unchanged | V (unchanged, manual-progress qualifier still missing, `goals/public.py:710-714`) |
| Steps 3, 4 (BR-GOA-57 / 55); E2-E7, E9, E12, C1 | reworded | C |

Total 57: 49/0/8 → **57: 50/0/7**.

### UC-GOA-02 create goal

Goal "Allow the user to create a new owner goal with valid milestones, linked entities, and calculated progress." **V → C** (`goals/schemas.py:37-56`, `goals/public.py:525-551`). Step 2 now names BR-GOA-57 (was a plain C sentence) C. Step 5 "checks the create goal request" V (unchanged generic). E1, E2, E4, C1 reworded C.
Total 39: 31/0/8 → **39: 32/0/7**.

### UC-GOA-01 accept plan (now "Accept plan proposal for goal")

Goal "The system updates Goal." (was "User with workspace write access accept plan (Goal)") V → V (`slot_check` fallback; generic actor keeps the "The system …" form by design, `fn_phrase.py:982-984`). Title no longer says "AI-proposed" (NW3 echo gone; titles not scored). Steps 2-5 reworded C; E1-E19 reworded (E11, E17 code-like) C; E17 pre-empted note V (unchanged).
Total **86: 69/0/17** (unchanged).

### UC-OWN-03 change password

| Element | Change | Class |
|---|---|---|
| Goal "Let the user replace the Account Owner's password after the current password is verified and the request passes authentication checks." | template → model | **V → C** (`routes.py:649-690`) |
| **E6 (BR-GEN-45) "Rejected with "CSRF token is invalid""** | condition lost (see R auth) | **C → V** |
| Step 6 "rejects the request with New password must differ from the current password when the new password matches the current password" | names the message and condition | C (`routes.py:672-675`) |
| Step 2 "checks the password change request" | generic, reworded | unchanged class |
| E1, E2 (55P03 kept), E3, E4, E5 (code-like), E8, E9 (code-like) | reworded | C |

Total 53: 49/0/4 → **53: 49/0/4**.

### UC-AUT-04 login (title now "POST /api/v1/auth/login Login Session")

Goal "Let the user sign in with email and password and start a Login Session only after origin, CSRF, attempt-limit, and credential checks pass." **V → C** (`routes.py:311-330`, order as in the docstring). Steps 4, 5 keep BR-GEN-33 / 34 with prose statements C. Step 3 "checks that the login request is well formed" V (unchanged generic). E5, E6 (55P03 kept), E7, E8, E9 (3/3 parts) C. Step 8 "creates a Login Session for the signed-in Account Owner" C. Title fell back to route + entity (presentation, not scored).
Total 51: 44/0/7 → **51: 45/0/6**.

### Lifecycles and tests

Lifecycle Task: BR-GOA-93/96 reworded, **13: 10/0/3** (unchanged). Lifecycle Goal: BR-GOA-94/95 reworded, **7: 7/0/0** (unchanged). Tests: only headings changed, **126: 62/0/64** (unchanged).

## Step 2: totals

| Page | Round 14 (slice27) | Round 15 (slice28) |
|---|---|---|
| F: goal/task | 183: 139/1/43 | 184: 143/1/40 |
| F: auth | 58: 48/0/10 | 58: 52/0/6 |
| R: goal/task | 105: 77/0/28 | 105: 78/0/27 |
| R: auth (28 + 4 GEN) | 32: 26/0/6 | 32: 23/0/9 |
| Delete task UC-GOA-05 | 47: 38/0/9 | 47: 38/0/9 |
| Create task UC-GOA-03 | 45: 42/0/3 | 45: 43/0/2 |
| Mark task UC-GOA-07 | 81: 73/0/8 | 81: 73/0/8 |
| Update task UC-GOA-08 | 70: 63/0/7 | 70: 63/0/7 |
| Edit goal UC-GOA-06 | 57: 49/0/8 | 57: 50/0/7 |
| Create goal UC-GOA-02 | 39: 31/0/8 | 39: 32/0/7 |
| Accept UC-GOA-01 | 86: 69/0/17 | 86: 69/0/17 |
| Change password UC-OWN-03 | 53: 49/0/4 | 53: 49/0/4 |
| Login UC-AUT-04 | 51: 44/0/7 | 51: 45/0/6 |
| Lifecycle Task | 13: 10/0/3 | 13: 10/0/3 |
| Lifecycle Goal | 7: 7/0/0 | 7: 7/0/0 |
| Tests (task-UC rows) | 126: 62/0/64 | 126: 62/0/64 |

| View | Round 12 (slice21) | Round 14 (slice27) | **Round 15 (slice28)** | vs round 14 |
|---|---|---|---|---|
| **All elements** | 1054: C 810 (76.9%) / W 0 / V 244 (23.1%) | 1053: C 827 (78.5%) / W 1 (0.1%) / V 225 (21.4%) | **1054: C 837 (79.4%) / W 1 (0.1%) / V 216 (20.5%)** | C +0.9, W 0, V −0.9 |
| All, without tests | 928: 748 (80.6%) / 0 / 180 (19.4%) | 927: 765 (82.5%) / 1 / 161 (17.4%) | 928: 775 (83.5%) / 1 (0.1%) / 152 (16.4%) | C +1.0 |
| **Old element types** | 760: C 563 (74.1%) / W 0 / V 197 (25.9%) | 760: C 582 (76.6%) / W 0 / V 178 (23.4%) | **760: C 591 (77.8%) / W 1 (0.1%) / V 168 (22.1%)** | C +1.2, W +1, V −1.3 |
| Old types, without tests | 634: 501 (79.0%) / 0 / 133 (21.0%) | 634: 520 (82.0%) / 0 / 114 (18.0%) | 634: 529 (83.4%) / 1 (0.2%) / 104 (16.4%) | C +1.4 |

Class changes since round 14: **V→C 15** (8 F goal cells: UC-GOA-04/05/02/03, UC-AUT-03/02/04/06; 5 UC goals: UC-GOA-05, 03, 02, UC-OWN-03, UC-AUT-04; BR-GOA-79 and UC-GOA-06 E11). **C→V 6** (F goal/task prose "… delete both"; BR-AUT-08 circular; BR-AUT-10 "active" lost; BR-GEN-45 no condition; UC-OWN-03 E6 = BR-GEN-45; UC-GOA-05 step 2 message only). **C→W 1** (F goal/task E3, NW5). **W→C 1** (F prose, NW3 gone). **Added 1** (actor "Signed-in user", C). Check: C 827 + 15 − 6 − 1 + 1 + 1 = 837; V 225 − 15 + 6 = 216; W 1 − 1 + 1 = 1; n 1053 + 1 = 1054.
Of the 15 V→C, 13 are goal sentences (X12-2: model goals kept after neutralising), 2 are BR-GOA-79 model wording. Of the 6 C→V, 3 are rule wording in this run (BR-AUT-08, 10, GEN-45 + its E row), 1 a dangling sentence after removal, 1 a step back to message-only form (model variance; round 13 had the same form).
If NW5 is scored V (as the BR-GOA-79 borderline was in round 14), the sample is W 0, V 217 (20.6%).

## Step 3: X12 live checks

| # | Item / check | Class | Evidence |
|---|---|---|---|
| 1 | X12-1: BR-GEN-65 on the rules page states all 8 parts | **C** | `fn-rules--cap-gen.md:78`: owner not found or `account_state != "disabled"` or `password_hash != ""` or `email is not None` or `default_workspace_id is not None` or `email_verified_at is not None` or `email_verification_source is not None` or `created_at != datetime(1970, 1, 1, tzinfo=UTC)` = `core/auth/recovery.py:35-44`, 8/8. FA-RUL-23 / AC-170 now met live |
| 2 | X12-1: BR-GEN-65 on lifecycle Owner | **C** | `fn-lifecycle--Owner.md:20`, same 8 parts |
| 3 | X12-1: every other row in the `rule_missing` form ("the X is not found or `…`") | **C** | BR-AUT-25 2/2 (`dependencies.py:121`) on the rules page and on UC-AUT-01 step 3 / E2, UC-AUT-02 E6, UC-AUT-03 step 3 / E2; BR-GEN-73 3/3 (`tasks/public.py:253`). BR-GEN-64 (4/4, `auth/public.py:74-80`) and BR-AUT-22 (3/3, `routes.py:392-402`) left that form for prose with every part |
| 4 | X12-1: `_not_found` coverage guard: no row has fewer parts than its condition | **C** | script over the 6 rules pages: 0 rows of that form with a part missing (slice27: 1, BR-GEN-65) |
| 5 | X12-2: run report | **C** | `goal_reasons` 9 of 32 (round 14: every write UC, 22-26), `generic_actor` 2 (UC-AUT-08, UC-AUT-05), `slot_check` 5, `conditional_effect_entity` 2; `goal_refused` filled for all 9 |
| 6 | X12-2: the 9 fallback goals have no placeholder and no doubling | **C** | UC-AUT-08 / 05 / 07 "The system deletes Login Session."; UC-AUT-01 "The system updates Login Session."; UC-ACC-04 "The system deletes Account Deletion Request."; UC-GOA-07 / 08 "The system updates Task."; UC-GOA-01 "The system updates Goal."; UC-OWN-02 "The client calls GET /api/v1/auth/setup-status.". 0 "(title)"/"(state)" in any goal cell (slice27: UC-GOA-07), 0 "Goal Goal"; the "Create goal Goal." form of concern 2 does not occur (no chooses-mode fallback with a named actor in this run) |
| 7 | X12-2: no generic actor in a fallback where the template named an actor | **C** | all 9 have a generic actor ("User with … access", "Timer", "External client"), so "The system …" / "The client …" is the designed form (`fn_phrase.py:982-985`). All 9 are true; all 9 stay V as templates (Q-FA-10). UC-ACC-04's "deletes Account Deletion Request" names only the sweep of old succeeded rows (`deletion_worker.py:172-184`) and not the erasure; the refused model goal "Erase the data of disabled accounts with pending deletion requests in resumable stages, so each request ends as complete or failed" was true |
| 8 | X12-2: model goals after `neutral_actor` (19 kept) | **V** | 18 read well and are true (e.g. UC-ACC-02 "using only the receipt token, even after the session has been revoked" = docstring `deletion_routes.py:142`; UC-AUTH-01 "only when token signing is configured" `dependencies.py:56-58`; UC-GOO-02 "while keeping at least one other sign-in method" `routes.py:1146-1147`; UC-GOA-04 `goals/public.py:806-820`). **UC-GOA-06 is garbled: "A workspace the user updates …"**. `_ARTICLE_GENERIC` (`actors.py:102`) matches only the actor phrase and an article directly before it, so a modifier between the article and the phrase ("A workspace user with write access", inferred: the refused text is not logged for kept goals) stays and the phrase becomes "the user" mid-noun-phrase |
| 9 | X12-2: the 2 `generic_actor` refusals | **V** | both refused goals were true ("Let a signed-in user with account write access end one of their other sessions …", "… end their current login session safely"). `neutral_actor` replaces "a signed-in user" (first alternative of `_GENERIC_WORDS`) and leaves "with account write access", so "the user with account write access" still matches `user with … access` and the goal falls back. Fix: match "signed-in user with … access" as one unit, or loop `neutral_actor` until `mentions_generic_actor` is false |
| 10 | X12-3: no "AI-proposed" / AI claim unsupported by source | **C** | 0 "AI-proposed", 0 "proposed by AI", 0 "AI-assisted" on 71 pages (slice27: 6 / 2 / 1). NW3 gone from F goal/task prose, `fn-overview.md` (system prose and capability row now "lets owners create, update, view, and delete goals and tasks") and the UC-GOA-01 title ("Accept plan proposal for goal"). The only "AI" on the 71 pages is design page `page-12.md` (Model Gateway, unchanged, true) |
| 11 | Mockups: "Mark (title) (state)" checkbox label (F goal/task line 310, row 317; also UC-GOA-07 trigger, F row 67, test row TS-UC-GOA-07-01) | **C** (not a defect class) | the label is the i18n template `"toggleTask": "Mark {title} {state}"` (`apps/web/locales/en-us/taskGoal.json:79`), filled at run time with the task title and "complete"/"incomplete" (`task-list.tsx:186`). The page renders `{x}` as `(x)`, as it does for "Editing revision (revision)" and "Expected revision (expected revision) but goal is at (revision)". It names a real label with its parameters; nothing invented. Presentation only: a reader may take "(title)" for literal text; a rule could render parameters as `{title}` or "<title>". X12-2 rightly removed it from goal sentences only |

Counts: 11 checks: **C 9 / W 0 / V 2** (both X12-2: the UC-GOA-06 garble and the 2 refusals `neutral_actor` could have kept). Goal sentences judged one by one: 9 fallbacks, all true, all V (template); 19 model goals, 18 C, 1 V (garble).

Side findings of this run (not X12 items):
- `removed_sentences` 12 left two dangling references in feature prose: F goal/task "Owners can create, update, view, and delete **both**." and F owner setup (`fn-feature--cap-9056fbe1`) "**The check** reports setup status …". X12-4's `_SAME_AS_PREV` covers "It"/"They", not "both"/"the check". V, nothing false.
- Two rule statements lost their condition in this run's wording: BR-GEN-45 (message only, 6 E rows) and BR-AUT-08 (circular). One lost a qualifier: BR-AUT-10 ("no account" for "no active account"), also BR-GEN-37 outside the sample. No model log is kept, so whether these are the 5 failed `rule_repairs` is not known.
- Q-FA-16 (BR-GEN-65 unstable): fixed in this run; one run is not proof of stability.

## Step 4: W sweep (71 pages)

Round 14 bar: 2 W on 71 pages (NW3, NW4), 1 in the sample (NW3).

| # | Where | Text | Source | Status |
|---|---|---|---|---|
| NW3 | F goal/task prose, overview, UC-GOA-01 title | "plans proposed by AI" | — | **gone** (X12-3, and the model no longer writes it) |
| NW4 | UC-ACC-04 step 2 and postcondition | was "deletes the Account Deletion Request record for the operation being processed" | `deletion_worker.py:172-184` | **gone**: now "The system deletes the Account Deletion Request." (the slice21/26 form: true, vague; V). The new fallback goal repeats the same vague claim |
| **NW5** (sample, borderline) | F goal/task, inline view-task use case (UC-GOA-10), E3 | "If no live task is found in the workspace **under a row lock**, the system shows "Task not found"." | the row cites `tasks/public.py:680-681`, inside `get_task` (`tasks/public.py:668-681`): a plain `select`, no `with_for_update`. BR-GOA-80 is one rule over three raise sites (`delete_task:task_missing_locked`, `task_missing_after_load`, `task_missing_on_get`, Traceability row 203); its new statement is true for the two locked sites it cites on the rules page (`:589-600`, `:806-816`) and false for the third | States a lock the view path does not take. Cause: a merged rule's statement reused on a row whose raise site differs (code: the E row takes the rule statement, not the site's own condition). Scored W; it is an implementation detail, so V is defensible, as for BR-GOA-79 in round 14 |
| **NW6** (outside the sample) | `fn-overview.md` system prose | "Visitors can sign in with a **username** and password or with Google." | `LoginRequest.identifier` is an email or omitted for account 1 (`core/auth/schemas.py:59-63`); a non-email identifier is refused with 401 (`routes.py:359-363`, `auth/public.py:22-38`); the login form label is "Email address" (`apps/web/locales/en-us/login.json:33`) | Names a sign-in method the source does not have. Model wording (system prose); the F auth page says "login identifier" and UC-AUT-04 "email" correctly |

Checked and true (meaning moved since slice27, outside the sample): rules BR-ACC-03..19, 26 (BR-ACC-17 code-like), BR-GOO-04..18 (BR-GOO-06 "the call lock identity for owner(session, owner.id) returns None" is garbled code, not false), BR-OWN-07..12, BR-GEN-30..80 (BR-GEN-39 now names the session as the holder of the password check, `routes.py:425-430`, which round 14 noted as loose: now right); UC-ACC-01, 02, 03, 04 (step 3 now a model sentence with the three checks instead of three joined messages: one of round 14's 10 message-only steps fixed), UC-AUT-01, 02, 03, 05, 06, 07, 08 (step 3 now names BR-AUT-13 with "token hash": the round-14 V noted there is fixed), UC-AUTH-01, 02, UC-GOA-04, UC-GOO-01 (steps 3-5 now say what is checked, `routes.py:1054-1075`), UC-GOO-02, UC-OTH-01, UC-OWN-01, 02; lifecycles AccountDeletionOperation phase/status, Owner; feature prose of caps 0a5fe730 (`routes.py:1031-1128`, link and login both issue a session), b5c9ffed (preview receipt required, `deletion_routes.py:100-101`), 9056fbe1, d0941e68, gen; overview capability rows.
Not W but noted: BR-ACC-11 "the response to the account deletion request is not successful" — the response is that of the deletion-status read (`account/deletion-api.ts:17-19`); "account deletion request" is also the entity name, so the row is ambiguous (V; round 14 had "deletion status response"). F e4115d2f prose "covers how users sign in" — the capability holds only the CSRF token and session list use cases (V). UC-GOA-05 E1 "If no goal is given …": the FA-RUL-22 "given" check covers rule statements, not use case E-row sentences (C by round 13's standard).

**W on 71 pages: 2 (NW5, NW6), 1 in the sample (NW5). Same count as round 14; NW3 and NW4 are gone.** Neither comes from X12 code. NW6 is model wording; NW5 is a rule-merge reuse (borderline).

## Step 5: remaining V in the sample (216), by cause

| Cause | Count (approx.) | Code rule could fix? |
|---|---|---|
| Test rows: scenario "Exception En: guard", main flow "the postconditions hold", no condition | 64 | **Yes**: copy the E-row condition into the scenario and list the postconditions (both are on the UC page). Unchanged since round 12 |
| Template goals (Q-FA-10): 9 fallbacks of 32 (round 14: all write UCs); in the sample UC-GOA-07, 08, 01, 06 (garbled) and 4 F cells (UC-GOA-06/07/08/01) + 3 F auth cells | ~11 (round 14: ~28) | Partly: the 2 `generic_actor` refusals are a `neutral_actor` gap (check 9); the 5 `slot_check` refusals were true sentences, so the check is stricter than needed; `conditional_effect_entity` (UC-GOA-07/08: "… and its goal progress") is by design |
| Steps that name a message, not a rule: 10 on 71 pages (script; round 14: 10): inline F-page UCs ×8, UC-GOA-05 step 2 (new), UC-AUT-01 step 6; UC-ACC-04 step 3 left the list | 9 in sample (8 F g/t + UC-GOA-05) | **Yes**: for a step that maps to several rules, list each rule with its statement (FA-UC-38 covers one rule only) |
| Generic steps ("checks the request", "checks the update request", "checks that the login request is well formed") | ~6 | Partly: replace with the validator's rule list, as UC-GOA-01 step 5 and UC-GOA-03 step 5 do |
| Vague field-limit rules ("has a value limit", "must pass its custom check", BR-GOA-04/11/18, BR-AUT-03/06/07) and duplicate pairs | ~12 | **Yes**: emit the bound from the Field/validator (`le=`, `max_length=`, regex) |
| Rule wording of this run: BR-GEN-45 no condition (+ UC-OWN-03 E6), BR-AUT-08 circular, BR-AUT-10 "active" lost | 4 | **Yes** for the first two: refuse a statement whose condition is empty or whose content words are a subset of the message (FA-RUL-18 already says so for a "when" clause; here the whole clause is the message), then use the raise-site code span. BR-AUT-10: FA-RUL-26 covers attribute qualifiers only; `get_active_account` → "active" is a call-name qualifier, so extend FA-RUL-26 to the called function's name |
| Qualifier losses (Q-FA-11): UC-GOA-06 step 6 (manual progress) and older ones | ~3 | No sound rule for model wording |
| Non-rejections and dead invariants worded as rejections (BR-AUT-14 re-raise, BR-AUT-15, BR-AUT-27) | 3 | **Yes**: classify re-raise and `RuntimeError("invariant violated…")` sites as internal |
| Dangling reference after a removed sentence (F prose "both") | 1 | **Yes**: extend `_SAME_AS_PREV` / the removal check to "both", "the check", "this", "these" |
| Pre-empted / unknown forms (UC-GOA-01 E17 "Normally pre-empted by E9", F mock spans) | rest of F g/t (~20) and UC-GOA-01 | Partly (FA-UC-34 dominance); mock cells are presentation |

NW4 (model wording): **resolved in this run** (step 2 is back to the true, vague form; no code rule was added, so it may return).

## Verdict

**Sample of 1,054 elements: C 79.4% / W 0.1% (1) / V 20.5%; old types 77.8 / 0.1 / 22.1. Best C and lowest V of the series (round 14: 78.5 / 0.1 / 21.4).**

- **W: 1 in the sample, 2 on 71 pages, same count as round 14, none from X12 code.** NW3 and NW4 are gone. New: NW5 (borderline: a merged rule's "under a row lock" reused on the unlocked view path, `tasks/public.py:668-681`) and NW6 (overview "username", model wording; login takes an email). With NW5 scored V the sample is W 0.
- **V not worse than round 14**: 216 vs 225 (20.5% vs 21.4%); old types 168 vs 178. The gain is X12-2: 13 goal sentences moved from template to correct. Losses: 3 rule statements of this run (BR-GEN-45, BR-AUT-08, BR-AUT-10), one dangling sentence, one step back to message-only form.
- **X12 items: fixed, with two gaps in X12-2.** X12-1: BR-GEN-65 shows all 8 parts on both pages, no row with missing parts. X12-2: fallbacks 9 of 32 (round 14: 22-26), no placeholder, no doubling; but `neutral_actor` garbles one kept goal (UC-GOA-06) and leaves "with … access" behind in 2 refused goals. X12-3: 0 AI claims. The "Mark (title) (state)" label is a real i18n template with parameters, not a defect class.
- **Functional track: closes under the brief's test only if NW5 is accepted as borderline (V).** Strictly, W is 1 in the sample and 2 on 71 pages; NW6 is model wording, NW5 is not (rule merge). The track's accuracy is the best of the series either way.

## Residuals for the spec's open points

- **Q-FA-10** (template goals): much reduced, not closed. 9 of 32 fall back (round 14: every write UC). Residual is code, not only model: (a) `neutral_actor` must consume a whole generic phrase including a leading modifier and a trailing "with … access" (UC-GOA-06 garble; UC-AUT-08/05 refusals); (b) `slot_check` refused 5 true goals (UC-AUT-01, OWN-02, AUT-07, ACC-04, GOA-01). Add an AC: given "A workspace user with write access updates …", Then the goal reads "The user updates …", never "A workspace the user …".
- **Q-FA-16** (BR-GEN-65 unstable): met in this run (8/8 on the rules page and lifecycle Owner) after X12-1. Keep open until a second run shows it; the comparison asked for in Q-FA-16 is no longer needed if X12-1 is the cause.
- **Q-FA-11** (qualifier loss): BR-AUT-10 lost "active" again (also BR-GEN-37). FA-RUL-26 reads attribute segments only; the qualifier here is in the called function's name (`get_active_account`). Candidate extension of FA-RUL-26.
- **FA-RUL-17 / FA-RUL-22** ("given" per operand): hold on rule statements (BR-GOA-46 C); not applied to use case E-row model sentences (UC-GOA-05 E1 "If no goal is given …"). Either extend to E rows or note the scope.
- **FA-RUL-18** (clause that repeats the message): BR-AUT-08 "when "Google sign-in is not configured" applies to the settings" passes; BR-GEN-45 has no clause at all. The rule should also refuse an empty condition and a quoted-message condition, then fall back to the raise-site span (`not _google_configured(settings)`, the `check_csrf` condition at `routes.py:533-541`).
- **FA-RUL-19 / FA-RUL-25** (rows of a merged rule): NW5 shows a merged rule's statement reused on a row whose own raise site has a different condition. Rows should take the raise site's condition when the rule spans sites with different locks or conditions (or FA-RUL-25 should split BR-GOA-80 by site).
- **FA-RUL-20, 21, 23, 24**: hold live (no lead-in echo; 55P03 kept on BR-GEN-50 and its rows as prose; BR-GEN-65 8/8; no `&lt;` in a code span).

## What could not be checked

- Rendered UI and runtime behaviour (static reading only). Citations were not re-checked beyond the rows above.
- Unchanged sample elements keep their round-fourteen class; counts are by hand (about ±5%).
- No model log is kept: the text of kept model goals before `neutral_actor`, and which rules were among the 5 failed repairs, are inferred, not read.
