# Accuracy audit, round eight (slice17 vs slice16)

Source of truth: `RadteamBaoDA/Umwelt-OS` at `31d120c` (clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`; HEAD verified; three modified scripts in the working tree are not read).
Pages: `slice17-functional_pages/` (new, 71 pages, claude-haiku-5-5) against `slice16-functional_pages/` (round seven).
Audit date: 2026-12-11. Read only. No `.env` read. No page or repo changed. This file is the only output.
Paths are repository-relative (`modules/tasks/…`, `modules/goals/…`, `core/auth/…`); `web/` = `apps/web/src/modules/`.

## Scope and method

- Classes C / W / V and counting units are those of round seven (`accuracy-audit-slice-round7.md`, Scope), which reuse round six and its recheck. U stays 0 and is not shown.
- Same 18-page sample, matched by endpoint / client function (the file names did not change between slice16 and slice17; titles did, see below). Tests: only the rows of the six task UCs (GOA-01, 03, 05, 07, 08 and the list-tasks UC), as in round seven.
- Method for the totals: every sample page was diffed against slice16 (`diff`), every changed, added or removed statement was classed against the source, and unchanged statements keep their round-seven class. Page totals = round-seven page total ± the deltas. Whole-page re-reads were done for the UC pages whose exception tables changed.
- Step-1 status words: FIXED (now correct), STILL-WRONG, REMOVED (gone, rightly), REMOVED-BUT-REAL (gone, but a user can trigger it), NOW-VAGUE.
- The X3/X4 items named by the caller (fresh identity, Shown binding, twin merge, catch-and-reraise, unmapped = 500, provenance, origin first, dedupe clause, envelope, lifecycle order; X4 losses and presentation) are judged in Steps 1, 2 and 5.

### Page mapping (same files, new titles)

| Round-seven sample page | slice17 title | Endpoint / function |
|---|---|---|
| F: goal/task `fn-feature--cap-3f0d8680` | "Goal and task planning for owners" | list tasks UC-GOA-10, get goal UC-GOA-11, list goals UC-GOA-09 inline |
| F: auth `fn-feature--cap-fc749882` | unchanged | — |
| R: goal/task `fn-rules--cap-3f0d8680` | 94 rules (was 110; 15 merged, BR-GOA-100 dropped; all renumbered) | — |
| R: auth `fn-rules--cap-fc749882` | 17 rules (was 30); 13 moved into merged `BR-GEN-*` rules of `fn-rules--cap-gen` | scored as the 17 plus the 5 merged GEN rules that absorbed them (GEN-25, 26, 27, 37, 42) |
| UC-GOA-05 / 03 / 07 / 08 / 06 / 02 / 01 | Delete task / Create owner task / Mark task state / Update task / Edit goal / Create goal / Accept plan Goal | as round seven |
| UC-OWN-03, UC-AUT-04 | Change the account password / Sign in with a password | `POST /api/v1/auth/password`, `POST /api/v1/auth/login` |
| Lifecycle Task, Goal; tests (task-UC rows) | same files | tests: 62 task-UC rows (was 65) |

Rule-id map used below (slice16 → slice17): 47→40, 49→42, 84→70, 89→75, 90→76, 96→81, 42→35, 45→38, 64→54, 78/71→61, 92→77, 93→78, 95→80, 97→82, 98→83, 99→84, 101→85, 104→88, 106→90, 109→93, 67→57, 68→58, 69→59, 73→63, 77→67, 58/51/91→44, 57/59/81→49, 52/53→45, BR-GEN-48 (55P03)→BR-GEN-35, BR-GEN-71/BR-AUT-16→BR-GEN-37, BR-AUT-09/20/21→BR-GEN-25.

## Step 1: every round-seven W item and loss

| # | Round-seven statement (short) | slice17 status | Evidence / new text |
|---|---|---|---|
| 5 | Create task: Side effects (conditional) Goal | REMOVED (rightly) | Line gone (`UC-GOA-03:9-11`). New id is `uuid7()` (`modules/tasks/public.py:428`), never in stored milestones (`modules/goals/public.py:515-519`). Fresh-identity gate works. |
| 7 | Create task: step 10 "may update Goal" | REMOVED (rightly) | Step and `opt may update Goal` arm gone. Step 9 "calculates the goal progress" stays (the helper does compute it, `goals/public.py:525`). |
| 10 | Create task: postcondition | REMOVED (rightly) | Only "creates the Task record". |
| N1 | Create task E7 goal revision exhausted | REMOVED (rightly) | Row and traceability gone. |
| N2 | TS-UC-GOA-03-08 | REMOVED (rightly) | Row gone. |
| 23 | Accept BR list: BR-GOA-78 (TaskCreate due XOR) | FIXED | Not listed; BR-GOA-71 (proposal) listed. Residue, not counted (unchanged since round seven): BR-GOA-03 and BR-GOA-07 (TaskCreate field twins) still listed on accept (`UC-GOA-01:102`), pre-empted by `goals/schemas.py:190-197`. |
| N3, N4 | Accept lists BR-GOA-92, BR-GOA-64 | FIXED | Neither (now 77, 54) is listed. |
| 30 | Login E6 "Authentication state changed" | FIXED | E5 Result `503: Sign-in is temporarily busy; retry shortly` (`core/auth/routes.py:376-385`). The When cell still opens with the 409 text (V-level wording, not counted). |
| 34 | Login lists the 55P03 rule with the raised text | STILL WRONG | Now BR-GEN-35 on `UC-AUT-04:71`, statement "Rejected with "Authentication state changed; retry the request" …" (`fn-rules--cap-gen:48`). The catalogue text is right for its raise site and for change password / reauthenticate (`routes.py:433-440`), wrong as a rule of login, where the user gets 503 (`routes.py:376-385`). |
| 36 | List tasks: filter break arm | FIXED | `break rejected … Invalid task filters` back in the UC-GOA-10 diagram (`fn-feature--cap-3f0d8680:216-218`). |
| 38 | List tasks: filter row filed as stored data | FIXED | E1 `422: Invalid task filters`; the stored-data block is gone (`tasks/routes.py:84-107`). |
| 50 | BR "or repeat a task" | STILL WRONG | BR-GOA-57 "… exceed 100 entries or repeat a task ID" (`fn-rules--cap-3f0d8680:70`); the only caller de-duplicates first (`modules/goals/public.py:611-613`, `dict.fromkeys`). X3 item 6 did not reach the real-model statement. |
| 61 | Test: server-generated task ID occupied | FIXED | TS-UC-GOA-01-18 expects "The request could not be completed"; UC row E18 `500`; BR-GOA-34 `(HTTP 500)`. `TaskConflict` is not caught by `modules/goals/routes.py:38-58` → app catch-all (`core/errors.py:358-372`). |
| R3 | Accept E manifest > 100 | REMOVED (rightly) | E row gone (stored manifest ≤ 100 by provenance). The catalogue keeps BR-GOA-59 (the guard exists in code; not counted). |
| N5 | TS-UC-GOA-01-10 manifest | REMOVED (rightly) | Row gone. |
| N6-N10 | "(shown as …)" copied into When / BR text | FIXED | No "(shown as" left in any functional page (the one hit, `page-9.md:121`, is prose "shown as "no text"", legitimate). |
| L2 | Deletion phase: only `complete` | FIXED (partly) | States list all ten phases, `[*] --> queued`, edges queued→auxiliary→remote→graph→storage→shared (`core/auth/deletion_cleanup.py:201-229`). Missing: shared→database→references→verify→complete (reached through stage helpers); those four nodes are isolated (V). |
| BR-GOA-100 | "Task can change from any state to datetime.now(UTC)" | REMOVED (rightly) | Gone; Task lifecycle unchanged. |
| R1 / loss | Update goal 409 Shown empty | FIXED | E9 Shown "This goal changed elsewhere. Your draft is retained; …" (`web/goals/goal-form.tsx:116, 371`). |
| R4 | Accept "goal_id must identify an active goal … Normally pre-empted" | NOW-VAGUE (still) | Now E16 "Normally pre-empted by E9". |
| Loss | Task-list checkbox disabled condition | FIXED | "Disabled when admin viewer is set or toggle mutation is in progress" (`web/tasks/task-list.tsx:184`). |
| Loss | Mark task Shown empty | FIXED on UC-GOA-07 | Every row shows `task.updateFailed` (`task-list.tsx:228`). The same text leaked into UC-GOA-08 (new W, Step 3). |
| 37 | List tasks step 1 "Review current task or fetch tasks" | NOW-VAGUE (still) | Unchanged. |
| New V | Template goal sentences | NOW-VAGUE (still, reworded) | "User with workspace write access accept plan (Goal)", "… mark (title) (state) (Task)", "… edit goal (Goal)"; create task / update task keep "The system creates/updates Task." Create goal and delete task now have real goals (C). |
| New V | UC table Goal cells empty | FIXED in form | Filled; four of them are the template above or "View/Search Goal" (V). |
| New V | "The system checks the request" steps | NOW-VAGUE (still) | "validates the update request", "receives the request …". Accept step 5 got worse: "The system validates the request." replaces the concrete sentence (C→V). |
| New V | Accept step 7 "recalculates completed at" | NOW-VAGUE (still) | Unchanged. |

Counts over the 20 round-seven W (5, 7, 10, 23, 30, 34, 38, 50, 61, R3, N1-N10): FIXED 11 (23, 30, 38, 61, N3, N4, N6-N10), REMOVED rightly 7 (5, 7, 10, R3, N1, N2, N5), STILL WRONG 2 (34, 50), REMOVED-BUT-REAL 0, NOW-VAGUE 0. Regression item 36: FIXED. L2 (outside the 20): fixed in part. Round-seven losses: 3 of 3 restored (one of them, the mark-task Shown text, over-applied; see Step 3).

### Caller's specific X3 checks

| Row | Truly unmapped? | Judgment |
|---|---|---|
| UC-ACC-02 E2 `500: The request could not be completed` | Yes: `RuntimeError` (`core/auth/deletion_routes.py:148-149`) is not caught by the route nor by any app handler except the catch-all (`core/errors.py:358-372`). | Status and text right, but the guard is dead: a missing token gives `operation = None` and the 404 at `:144-147` first. The When "when the deletion receipt token is missing" therefore contradicts the source (the user gets 404): **W** (outside the sample, not in totals). |
| UC-AUT-01 E4 (the caller's "E9") | Yes: `RuntimeError` at `core/auth/routes.py:1174-1175`. | Dead invariant: `csrf_is_current` is true only when `existing_token` is truthy (`:1166-1170`). Listed as a user exception and as main-flow step 6 "does not break this rule: The request could not be completed": **V**. |
| UC-OWN-01 E7 | Yes: `ValueError` from `provision_bootstrap_account_in_uow` (`core/auth/public.py:48-49`); `create_owner` catches only `IntegrityError` (`routes.py:277-281`); no app handler for `ValueError` (`DomainError` subclasses `Exception`, `core/errors.py:22`). | 500 right; unreachable (`hash_password` of a validated 12-128 char password is never empty, `routes.py:270-272`): **V**. |
| BR-GEN-48 → BR-GEN-35 raised text in catalogue | — | Acceptable in the catalogue (true for every raise site and for change password / reauthenticate, where 409 is what the user gets); wrong only as a listed rule of login (item 34). |

Quick checks: `fn-tests--cap-fc749882.md:97` "| 0 | rejected |" is the first row of the boundary table "Boundary values of Reauthenticate password" (0 rejected, 1 accepted, 128 accepted, 129 rejected; `ReauthenticateRequest.password` 1..128): legitimate (the column holds a length; a "Length" header would read better). `{name}` on `page-4.md:46/178` and `page-6.md:37/60/80` are inside code blocks / code spans (`step-{idx}`, `chat.templates:{workspace_id}:{user_id}`, `chat-response:{run_id}`, a Python `return_value=(source, row, {})`): legitimate. The real placeholder defect is elsewhere: route paths rewritten to "DELETE /api/v1/auth/sessions/(session id)" (`fn-feature--cap-fc749882:58`, `fn-tests--cap-fc749882:9`) and "Proposed milestones ((count))" (`fn-feature--cap-3f0d8680:325`).

## Step 2: per-page deltas (page groups)

Each line: what changed against slice16, its class, and the source line for every W.

### Group A: task use cases (UC-GOA-03, 05, 07, 08)

| Page | Change | Class |
|---|---|---|
| UC-GOA-03 create | Side-effect line, step 10, postcondition, E7, BR-GOA-47 in BR list, `opt` arm + inner arrow: removed | 4 W, 3 V gone |
| | E1 When "… both a due date and a due time are set **for the next occurrence**" (tasks have no recurrence; `modules/tasks/schemas.py:35-38`) | C→V |
| | E1-E3 Result `422: "Request validation failed" (detail: "<validator text>")` | C (envelope right, `core/errors.py:313-330`; detail entries carry a "Value error, " prefix, minor) |
| | Shown empty on every row (the form shows `task.writeFailed` / `task.ownerMissing`, `web/tasks/task-form.tsx:266, 298-301`) | loss carried from slice16, not counted |
| UC-GOA-05 delete | E5 "(shown as …)" note gone, `(HTTP 409)` added | W→C |
| | Goal "Remove a task from a workspace so it no longer appears in live views while its history is kept." | C (was C) |
| | BR list drops BR-GOA-100 | V gone |
| UC-GOA-07 mark | E14 note gone | W→C |
| | 14 Shown cells "Task update failed. Refresh the task …" (`task.updateFailed`, `web/tasks/task-list.tsx:226-228`) | +14 C |
| | Break arms 4 → 1 (arm label = the Shown text) | −3 C (facts stay in the table) |
| | E5 "for the next occurrence" | C→V |
| | BR list 24 → 22 (merged twins) | −2 C |
| UC-GOA-08 update | E14 note gone | W→C |
| | **11 new Shown cells** (E1-E8, E11-E13) "Task update failed. Refresh the task …" | **+11 W**: this UC runs from the Task form, which shows `task.writeFailed` "Could not save the task changes." or, on 404, `task.ownerMissing` (`web/tasks/task-form.tsx:265-266, 298-301`; `web/shared/owner-failure.ts:13-15`). `task.updateFailed` is the Task *list* footer (`task-list.tsx:226-228`). |
| | Break arms 4 → 2: arm 1 "Task update failed …" | 1 W (same evidence), arm 2 "This task changed elsewhere …" C, −4 C |
| | E5 "for the next occurrence" | C→V |
| | BR list 24 → 22 | −2 C |

### Group B: goal use cases (UC-GOA-06, 02, 01)

| Page | Change | Class |
|---|---|---|
| UC-GOA-06 edit goal | E9 Shown `goal.conflictDraftRetained` | +1 C (R1 fixed) |
| | **E12 "A goal may contain at most 100 milestone, task, and entity references" (HTTP 422) removed**; only the GoalRead stored-data row C1 (`goals/schemas.py:134-136`) is left | −1 C; REMOVED-BUT-REAL: the guard is request-reachable (`modules/goals/public.py:683-691` counts submitted milestones + their distinct task links + entities; 40 linked milestones + 30 entities pass `GoalUpdate` (70 ≤ 100, `goals/schemas.py:92-97`) and fail here with 110) |
| | Validator rows → envelope form; step wording | C |
| | BR list 20 → 18 | −2 C |
| UC-GOA-02 create goal | Goal now a real sentence | V→C |
| | BR list 12 → 11 | −1 C |
| UC-GOA-01 accept | E12 note gone | W→C |
| | E9 manifest > 100 removed | W gone (R3) |
| | **E14 "A goal may contain at most 100 milestone, task, and entity references" removed** (only stored-data C1 left) | −1 C; REMOVED-BUT-REAL: `_check_plan_bounds` adds existing milestones, links and entities to the proposal's milestones and tasks (`modules/goals/public.py:907-920`); a goal with 60 milestones + a proposal of 25 milestones and 25 tasks passes the proposal bound (50) and fails here |
| | C2 (TaskCreate due_at, pre-empted) merged into E1 "also checked later at …" | V gone |
| | E18 `500: The request could not be completed` (was raw "Server-generated … occupied" without status) | V→C |
| | Step 5 "The system validates the request." (was the concrete offset / entity check) | C→V |
| | BR list 35 → 29 (BR-GOA-64, 78, 92 out = items N4, 23, N3; BR-GOA-69 manifest out; 2 twin merges) | −3 W, −3 C |

### Group C: auth use cases (UC-OWN-03, UC-AUT-04)

| Page | Change | Class |
|---|---|---|
| UC-OWN-03 change password | **E1 "Too many authentication attempts" when "the count of remaining attempts is a whole number greater than 0"** | C→**W**: change password calls only `_allow_attempt(…, "reauthenticate")`, which rejects when the per-address count > 5 or the global count > 20 (`core/auth/routes.py:168-173, 666`); the "remaining" test is the login lock TTL (`:200-205`), and it measures seconds, not attempts. |
| | **E4 "CSRF token is invalid" when "the request origin is not allowed or the CSRF token is not valid for the owner session (only when `body.purpose in {"login", "invitation"}`)"** | C→**W**: the check here is `_valid_csrf` + session `csrf_hash` (`routes.py:533-541`); the purpose qualifier belongs to `google_start` (`routes.py:719-722`). |
| | E3-E5 (owner missing; session missing / foreign / expired; no active account) merged into one row "when no account is found for the session" | 3 C → 1 V (conditions of `routes.py:487-492, 519-532` lost) |
| | Diagram: Owner and AuthSession now separate participants, extra `writes` arrow | +1 C |
| | BR list 16 → 14 | −2 C |
| UC-AUT-04 login | E6 → E5 Result 503 | W→C (item 30) |
| | **E2 CSRF** with the `body.purpose` / origin condition | C→**W**: login checks only the anonymous double-submit token (`routes.py:315-316`); origin is E1. |
| | **E4/E5 merged** into one "Too many authentication attempts" row with the "remaining attempts" condition | 2 C → 1 **W** (`routes.py:168-173` per-address > 5; `:200-205` lock TTL > 0 seconds) |
| | E8/E9 merged; the "no active account" disjunct (`routes.py:390-399`) dropped | 2 C → 1 C |
| | Title now "Sign in with a password" (raw endpoint title fixed) | not counted |
| | BR list 20 → 17; BR-GEN-35 (55P03, raised 409 text) still listed | item 34, 1 W kept |

### Group D: feature and rule pages

| Page | Change | Class |
|---|---|---|
| F goal/task | UC-GOA-10 E1 filters back as a request row + break arm | W→C, +1 C |
| | UC-GOA-11 E1 Shown "This goal no longer exists or is unavailable." (`goal.ownerMissing` via `ownerFailureKey`) and arm label | +1 C |
| | Map edge create task → Goal `R/U` → `R` (dotted) | V→C |
| | UC table: create goal Goal real; others filled with the template | V→C (1) |
| | Field Limits: `expectedrevision` → "expected revision"; duplicate title rows 5 → 2 | V→C; −2 C −1 V (the "Task title at least 1" row is no longer shown: minor loss) |
| | Mock: "Date-only deadline: Disabled when due at is set", "Retry: Enabled when live goal is not in progress", checkbox disabled condition | V→C, V→C, +1 C |
| | **Mock: "Load current task: Enabled when refreshing is set"** | V→**W**: `disabled={refreshing}` (`web/tasks/task-form.tsx:148`) |
| | **Mock: "Delete goal: Enabled when `disabledConfirm \|\| writesPending \|\| …`"** | V→**W**: that expression is the `disabled` prop (`web/goals/goal-detail.tsx:127-133`) |
| | **Mock: "Edit goal: Enabled when `disabled`", "Refresh current goal: Enabled when `disabled`"** | V→**W** ×2: `disabled={disabled}` (`goal-detail.tsx:224, 258`) |
| | Mock "Confirm acceptance: Enabled when `!pending && confirmationReady(…)`" | V (right polarity, still code) |
| F auth | Prose now two correct sentences; UC-AUT-02 goal real | 2 V→C |
| | **Mock "Change password: Enabled when not ready or change is in progress"** | V→**W**: `disabled={!ready \|\| change.isPending}` (`web/account/change-password-dialog.tsx:147`) |
| | UC table trigger "DELETE /api/v1/auth/sessions/(session id)" | presentation (route placeholder rewritten), not counted |
| R goal/task | 15 duplicate rules merged (title ×6→2, cleared ×6→3, reference limits ×7→3, entity ×4→2, due XOR ×2→1); BR-GOA-100 dropped | −15 C, −1 V |
| | BR-GOA-04 "Due instant offset required" (was `DueInstantOffsetRequired`) | V→C |
| | BR-GOA-40 (goal revision exhausted) without the "(shown as …)" notes, `(HTTP 409)` | W→C (N10) |
| | BR-GOA-57 "or repeat a task ID" | W kept (item 50) |
| | BR-GOA-58 lookup "asks for more than 100 IDs" (duplicate clause dropped) | C |
| | BR-GOA-61 "… set for the next occurrence" | wording V (twin of the old BR-GOA-71 V/78 C; counted once as kept class) |
| | Not counted (unchanged since round seven, same cause as 50): BR-GOA-46 "or repeats a goal" — every caller passes `sorted({…})` (`modules/tasks/public.py:377`) |
| R auth (17 + 5 GEN) | 17 page rules: 11 C, 6 V (AUT-03/06 duplicates, 07 "required format", 11 retry, 12 dead invariant now "(HTTP 500)", 16 "binding is not stored") | — |
| | **BR-GEN-25** CSRF: one statement for 7 raise sites with the `google_start` condition (`fn-rules--cap-gen:38`, trace `:113`) | **W** (`routes.py:315-316`, `dependencies.py:180-185, 210-217`, `routes.py:533-541` have no purpose / origin clause) |
| | **BR-GEN-37** throttle: `_allow_attempt` and `_login_precheck` merged, condition "count of remaining attempts > 0" | **W** (`routes.py:168-173, 200-205`) |
| | BR-GEN-27 "Authentication required when no account is found for the session" for 14 raise sites (token missing, idle, expired, row missing, inactive account …) | V |
| | BR-GEN-26 origin, BR-GEN-42 password incorrect | C |

### Group E: lifecycles and tests

| Page | Change | Class |
|---|---|---|
| Lifecycle Task | rule ids only | 13: 10/0/3 unchanged |
| Lifecycle Goal | BR-GOA-106 (progress) no longer listed as state rule | V gone → 7: 7/0/0 |
| Lifecycle phase (Step 4 only) | see L2 | 10: 9/0/1 (V: chain end missing) |
| Lifecycle Owner, status (Step 4 only) | rule ids, UC names | unchanged (10: 9/0/1; 17: 17/0/0) |
| Tests (task-UC rows) | TS-UC-GOA-03-08, 01-10 (W) and 01-15 (C, plan bound; lost with E14) removed | −2 W, −1 C, −3 V |
| | TS-UC-GOA-01-18 expects "The request could not be completed" | W→C (item 61) |
| | TS-UC-GOA-07-02…15 expect `task.updateFailed` | C (right) |
| | **TS-UC-GOA-08-02…09, 12…14 expect "Task update failed. Refresh the task …"** | **11 C→W** (same evidence as UC-GOA-08 Shown) |
| | ".;" gone | presentation fixed |

## Step 3: totals, slice16 vs slice17

Per page: n: C/W/V. Old element types = all minus arrows / break arms, Shown cells, map edges, mock elements and mock rule cells, ER, Field Limits and stored-data rows (as round seven).

| Page (s17) | slice16 all | slice17 all | slice16 old | slice17 old |
|---|---|---|---|---|
| F: goal/task | 182: 124/1/57 | 182: 131/4/47 | 68: 35/1/32 | 68: 37/0/31 |
| F: auth | 57: 46/0/11 | 57: 48/1/8 | 14: 7/0/7 | 14: 9/0/5 |
| R: goal/task | 110: 78/2/30 | 94: 65/1/28 | = all | = all |
| R: auth (17 + 5 GEN) | 30: 21/0/9 | 22: 13/2/7 | = all | = all |
| Delete task UC-GOA-05 | 48: 38/1/9 | 47: 39/0/8 | 32: 26/1/5 | 31: 27/0/4 |
| Create task UC-GOA-03 | 52: 39/4/9 | 45: 38/0/7 | 39: 29/4/6 | 34: 28/0/6 |
| Mark task UC-GOA-07 | 69: 57/1/11 | 78: 66/0/12 | 56: 48/1/7 | 54: 46/0/8 |
| Update task UC-GOA-08 | 72: 62/1/9 | 79: 57/12/10 | 56: 49/1/6 | 54: 47/0/7 |
| Edit goal UC-GOA-06 | 57: 49/0/8 | 55: 47/0/8 | 46: 41/0/5 | 43: 38/0/5 |
| Create goal UC-GOA-02 | 40: 30/0/10 | 39: 30/0/9 | 30: 23/0/7 | 29: 23/0/6 |
| Accept UC-GOA-01 | 92: 65/5/22 | 83: 62/0/21 | 74: 50/5/19 | 66: 47/0/19 |
| Change password UC-OWN-03 | 52: 47/0/5 | 49: 41/2/6 | 38: 35/0/3 | 34: 28/2/4 |
| Login UC-AUT-04 | 52: 41/2/9 | 47: 35/3/9 | 41: 34/2/5 | 36: 28/3/5 |
| Lifecycle Task | 13: 10/0/3 | 13: 10/0/3 | = all | = all |
| Lifecycle Goal | 8: 7/0/1 | 7: 7/0/0 | = all | = all |
| Tests (task-UC rows) | 130: 61/3/66 | 124: 50/11/63 | = all | = all |

| View | Round 7 (slice16) | Round 8 (slice17) |
|---|---|---|
| **All elements** | 1064: C 775 (72.8%) / W 20 (1.9%) / V 269 (25.3%) | **1021: C 739 (72.4%) / W 36 (3.5%) / V 246 (24.1%)** |
| All, without tests | 934: 714 (76.4%) / 17 (1.8%) / 203 (21.7%) | 897: 689 (76.8%) / 25 (2.8%) / 183 (20.4%) |
| **Old element types** | 785: C 554 (70.6%) / W 20 (2.5%) / V 211 (26.9%) | **723: C 503 (69.6%) / W 19 (2.6%) / V 201 (27.8%)** |
| Old types, without tests | 655: 493 (75.3%) / 17 (2.6%) / 145 (22.1%) | 599: 453 (75.6%) / 8 (1.3%) / 138 (23.0%) |
| All, without the one Shown-binding bug (23 W, cause 1 below) | — | 998: 739 (74.0%) / 13 (1.3%) / 246 (24.6%) |

Read: 18 of the 20 round-seven W are gone, but 34 new W appeared, 23 of them from one cause (Shown text of the task list bound to the task-form use case, repeated in the Shown column, one break arm and 11 test rows). Without that cause W falls from 1.9% to 1.3%. The sample shrank by 43 elements, mostly from rule merging (−16 rules, −13 BR-list entries) and row merging (−4 exception rows).

| Group | slice16 | slice17 |
|---|---|---|
| Exception rows | 99: 86/7/6 | 92: 79/4/9 |
| Shown cells | 13: 13/0/0 | 40: 29/11/0 |
| Arrows / break arms | 129: 88/0/41 | 124: 84/1/39 |
| Mock elements | 33: 31/0/2 | 33: 31/0/2 |
| Mock rule / Enabled-Disabled cells | 14: 6/0/8 | 15: 9/5/1 |
| ER relations | 2: 2/0/0 | 2: 2/0/0 |
| Feature-map edges | 31: 27/0/4 | 31: 28/0/3 |
| Stored-data rows | 11: 4/1/6 | 9: 4/0/5 |
| Field Limits (sample pages) | 26: 23/0/3 | 23: 22/0/1 |
| Validator rows | 31: 29/0/2 | 31: 26/0/5 (3 "for the next occurrence") |

### New W (34 in the sample) and their causes

| # | Where | W | Cause |
|---|---|---|---|
| N11-N21 | UC-GOA-08 Shown E1-E8, E11-E13 | 11 | Shown bound by client API function (`updateTask`), not by the calling screen: the task-list `onError` text was taken for the task-form use case (X4 1b) |
| N22 | UC-GOA-08 break arm 1 | 1 | same |
| N23-N33 | TS-UC-GOA-08-02…09, 12…14 | 11 | same (expected = Shown) |
| N34, N35 | UC-AUT-04 E2, UC-OWN-03 E4 CSRF condition with `body.purpose` | 2 | Same-message rule merge across raise sites (X4 3): one condition kept for 7 sites |
| N36, N37 | UC-AUT-04 E4 (merged throttle), UC-OWN-03 E1 | 2 | same merge (`_allow_attempt` + `_login_precheck`), plus the TTL misread as "remaining attempts" |
| N38, N39 | BR-GEN-25, BR-GEN-37 (catalogue) | 2 | same |
| N40-N44 | Mock "Enabled when" cells: Load current task, Delete goal, Edit goal, Refresh current goal, Change password | 5 | Enabled/Disabled humaniser (X4 2a) labels a `disabled` expression "Enabled when" (polarity not tracked) |

Spread outside the sample (not in totals): the CSRF `body.purpose` condition is on 7 UC pages where it is wrong (ACC-01, AUT-04, AUT-05, AUT-06, GOO-02, OWN-01, OWN-03; right only on AUT-02); the "remaining attempts" condition on 6 (ACC-01, AUT-02, AUT-04, AUT-06, OWN-01, OWN-03); BR-GEN-27 "no account is found for the session" replaces 14 distinct auth conditions on 8 pages (V). UC-ACC-02 E2 (Step 1, W). "Delete my account: Enabled when ready is set" (`fn-feature--cap-b5c9ffed:66`) drops `deletion.isPending` (V).

### New losses (real facts in slice16, gone in slice17)

| # | Lost fact | Source | Cause |
|---|---|---|---|
| L-a | Edit goal E12: 422 "A goal may contain at most 100 milestone, task, and entity references" from the request (milestones + linked tasks + entities) | `modules/goals/public.py:683-691` | Rule merge (X4 3) fused this guard with the `GoalRead` response validator (`goals/schemas.py:131-137`) and the plan-bounds guard into BR-GOA-44; the UC kept only the stored-data row of the projection twin (the twin merge kept the wrong twin: the response projection is never reached when the request guard fires). |
| L-b | Accept E14: the same 422 from `_check_plan_bounds` (existing + proposed references) and its test TS-UC-GOA-01-15 | `modules/goals/public.py:907-920` | same |
| L-c | Login: per-address throttle (> 5 attempts per minute → 429) as its own row | `core/auth/routes.py:168-173` | same-message merge with the login lock row |
| L-d | Login: "no active account" disjunct of the 401 | `routes.py:390-399` | E8/E9 merged |
| L-e | Change password: 401 when the session row is missing, belongs to another owner or has expired; 401 when no active account | `routes.py:487-492, 526-532` | merged into one vague row |
| L-f | Catalogue: "Session not found" (404) when the revocation removes zero sessions; idle-timeout rule as its own rule | `routes.py:1275-1276`; `core/auth/dependencies.py:129-130` | merged into BR-GEN-27 / dropped (the idle wording survives only in UC-AUT-01 step 3) |
| L-g | Field Limits "Task title at least 1 character" | `modules/tasks/schemas.py:18, 49` | duplicate-row clean-up kept "Goal title at least 1" and a generic "title at most 500" |
| L-h | Break arms for mark / update task (4 → 1 / 2) | — | arms grouped by Shown text; facts stay in the tables (not a fact loss) |

## Step 4: lifecycle pages

| Lifecycle | slice16 | slice17 | Findings |
|---|---|---|---|
| Task | 13: 10/0/3 | 13: 10/0/3 | Unchanged template; no "any state to datetime.now" rule (X3 8c holds). |
| Goal | 8: 7/0/1 | 7: 7/0/0 | Progress rule no longer listed as state-dependent. |
| Owner | 10: 9/0/1 | 10: 9/0/1 | Unchanged; BR-GEN-49 still raw (`owner.created_at differs from datetime(1970, 1, 1, tzinfo=UTC)`). Edge active → disabled still only in prose. |
| Deletion phase | 6: 4/1/1 | 10: 9/0/1 | L2 fixed in part: ten states, five correct edges (`deletion_cleanup.py:201-229`), "set to complete" (`deletion_worker.py:54`). V: shared→database→references→verify→complete not drawn (stage helpers `_erase_shared_stage` etc., `deletion_cleanup.py:230-237`). |
| Deletion status | 17: 17/0/0 | 17: 17/0/0 | Unchanged. |

## Step 5: presentation (X4 items)

| Round-seven defect | slice17 | Where |
|---|---|---|
| "(shown as …)" repeated | FIXED | — |
| `expectedrevision`, `stale_revision state`, `DueInstantOffsetRequired` | FIXED | "expected revision", "stale revision", "Due instant offset required" |
| `key`, `position`, `next`, "Userinfo sub" | NOT (left by design) | BR-GOA-64 condition now raw code: "payload.goal_id differs from goal_id, key is empty, len(key) is greater than 128 …" (`UC-GOA-01` E17; worse than slice16) |
| `{title}` / `{revision}` placeholders | FIXED in form, new side effects | "Mark (title) (state)"; "Expected revision (expected revision) but task is at (revision)" reads oddly; "Proposed milestones ((count))" (`fn-feature--cap-3f0d8680:325`); route path "DELETE /api/v1/auth/sessions/(session id)" (`fn-feature--cap-fc749882:58`, `fn-tests--cap-fc749882:9`) — a route path is not a UI placeholder |
| `SESSION_COOKIE` as entity | FIXED | UC-GOO-01 |
| Raw endpoint titles UC-AUT-04 / 02 | FIXED | "Sign in with a password", "Start Google sign-in"; new raw title UC-AUTH-02 "GET /api/v1/auth/sessions"; UC-GOO-01 still raw |
| Duplicates | FIXED (Field Limits, map node); PARTLY (rules) | Still duplicated: BR-GOA-05/06, 12/13, BR-AUT-02/03, 04/06, BR-GEN-05/06, 15/16, 18/19 (min/max split) |
| "AuthSession , Owner" | FIXED | separate participants and "auth session and Account Owner" |
| Empty cells | FIXED (UC table Goal, tests) | Goal cells now template text (V) |
| ".;" | FIXED | — |
| "verifies cookie, submitted." | reworded, still unreadable | "The system checks cookie and submitted." (`UC-AUT-04` step 6) |
| "the step fails (6 checks)" | FIXED | "any of the 6 checks of this step fails" (`UC-GOO-01` E2) |
| Truncated label | FIXED | full labels up to 60 chars |
| Enabled/Disabled raw code | FIXED in form, polarity wrong on 5 sample cells | see N40-N44 |
| New: template goal | — | "User with workspace write access accept plan (Goal)", "… mark (title) (state) (Task)" (ungrammatical); UC-GOA-01 title "Accept plan Goal" |
| New: invented qualifier | — | "set for the next occurrence" on the due-XOR rows and BR-GOA-61 (4 places) |
| New: steps naming a message as a rule | — | "checks that the request does not break this rule: Task not found." / "…: The request could not be completed." (UC-GOA-10 step 5, UC-AUT-01 step 6) |
| Mermaid / tables | no parse risk seen; no form or script tags | — |

## Remaining W (36) by cause, with a code rule that would prevent each

| # | Cause | W (all / old types) | Items | Code rule |
|---|---|---|---|---|
| 1 | Shown text bound by the client API function, so the handler of another screen that calls the same function is used | 23 / 11 | N11-N33 | Bind Shown (and the test "expected") to the error display of the component reached from the use case's own trigger control; when two components call one client function, take only texts rendered by the trigger's component or its children, and never apply a "one text for all errors" handler (X4 1b) from a component that is not on that path. |
| 2 | Rules merged by message across raise sites whose conditions differ; the merged statement keeps one site's condition and its `only when` qualifier | 6 / 6 | N34-N39 | Merge only when message, status and normalised condition are all equal; otherwise keep one rule per condition. A UC row takes its When text from the raise site on its own walk; drop any `only when <param>…` qualifier whose parameter is not a parameter of a function on that walk. |
| 3 | Enabled/Disabled polarity not tracked | 5 / 0 | N40-N44 | Store the prop with the expression; `disabled={e}` renders "Disabled when words(e)"; write "Enabled when" only for an expression the code itself negated (or after negating `e` and simplifying `!!`). Test: `disabled={refreshing}` → "Disabled when refreshing is set". |
| 4 | Rule of the raise site listed on a use case whose handler remaps the exception | 1 / 1 | 34 | When catch-and-reraise remaps a guard on this UC's path (X3 3b), list the remapped statement for this UC (or a UC-specific note "answered 503 …") instead of the raw rule id; the catalogue keeps the raised text. |
| 5 | Dedupe clause survives in the real-model statement | 1 / 1 | 50 (and BR-GOA-46, uncounted) | X3 item 6 drops the clause from `condition_text`, but the model still writes it from the code. Check the final statement: when the dedupe proof holds, reject or rewrite a statement that contains "repeat", "duplicate" or "unique" for that collection (deterministic post-check after the model call). |

Old-type W 19 = cause 1 (11 test rows) + cause 2 (6) + cause 4 (1) + cause 5 (1). Not in the 36 but worth a rule: (a) the two REMOVED-BUT-REAL rows (L-a, L-b): when twins share a message, keep the request-reachable guard (one whose inputs come from the request, X3 5) as the E row and drop the response-projection twin, never the reverse — no sound rule is needed beyond "a response-model validator is never a twin of a request guard"; (b) dead invariants listed as exceptions (UC-ACC-02 E2, UC-AUT-01 E4, UC-OWN-01 E7): a `raise` whose condition contradicts a dominating branch (`if token: … if token is None: raise`, `if a and …: if a is None: raise`) is dead — sound for simple truthiness facts on the same name, "no sound rule" beyond that (hash results).

## What could not be checked

- Rendered UI and runtime behaviour (static reading only); page citations were not re-checked.
- Unchanged statements keep their round-seven class; per-statement classes of round seven are not on file, so removed duplicates were assumed to carry the class of the rule they duplicate (C), and removed template items V. Counts are by hand (about ±5%).
- R: auth is scored as its 17 rules plus the 5 GEN rules that absorbed its old rules, so the page is not strictly the same unit set as round seven.
- The X3 item-50 and X4 template-goal changes were reported "visible only with a real model"; this run is the real-model run (claude-haiku-5-5), and both are as described above.
