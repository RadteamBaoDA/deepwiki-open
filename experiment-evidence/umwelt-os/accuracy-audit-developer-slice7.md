# Accuracy audit, developer pages slice7 (design wiki)

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c` (working tree has 3 modified scripts outside the slice; not used).
Pages: `slice7-design_pages/` (15 pages, model `claude-haiku-5-5`, engine v2, comprehensive, included dirs tasks/goals/auth/account/en-us).
Method: as in `accuracy-audit-developer-slice4.md`. Unit = one sentence, table row or Mermaid edge. Headings, code blocks, file lists and Sources lines are not units. C correct, W wrong (contradicted by source), V vague or unverifiable (includes meta text, near-duplicates and broken text). U is folded into V in this audit. Counts by hand, about ±5%.
Audit date: 2026-12-11. Read only. No `.env` read. No page or repo changed. This file is the only output; it was written page by page.

Generator facts (from `slice7-design_run_report.json`): removed identifiers 1, meta lines 16, diagram edges 0, `removed_units_total` 19 (text kept); `rewritten_units` 0 (empty list); `truncated_tails` is an integer 4, not a list (tail text not saved); issues: overview `retried_empty, tail_cut`, architecture `tail_cut, retried_repetition`, key_flows `tail_cut, tail_cut`. `pre_check_pages` is saved for all 15 pages, so removals can be checked against the text they were cut from.

Line numbers below are lines in `slice7-design_pages/<page>.md`.

## Task 1: page-by-page scoring

### architecture.md (n 123: C 112 / W 1 / V 10)

Final text equals `pre_check_pages.architecture` apart from Sources (no unit removed). Tail cut flagged, but the page ends on a complete paragraph (`:182`).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :75 | "The repository provides 29 HTTP endpoints across three route modules." | 29 is right (table `:101-129`), but they live in four route modules: `core/auth/routes.py:63`, `core/auth/deletion_routes.py:30`, `modules/goals/routes.py:28-30`, `modules/tasks/routes.py:29-31` (each its own `APIRouter`). |

V: `:22` "modules depend on each other only through public interfaces" (over-general: `modules/tasks/public.py:25` imports `core.auth.models.Owner`); `:30` Sources line carries model prose "`[modules/goals/public.py:1-1125]` is not a valid label, so the layout is grounded in:" (invented range, goals `public.py` has 1262 lines); `:75` "is in table:http_endpoints" (internal label leaked) and "The sections below group them by resource." (meta); `:91` "AI-proposed plan" (unverifiable, as slice4 U); `:165` "The owner account is a singleton" (only account 1 is the bootstrap owner; `get_active_account` admits other accounts with the rollout flag, `core/auth/public.py:69-70`); `:170` "declared per endpoint with an action name" (guards are `Depends(require_account…)`, no action names) and "registered as auth permissions, with `accept_account_deletion` sourced from the guard" (fact-key residue); `:176` "edit form and delete dialog are guarded for non-admin viewers" (they are shown only when `!isAdminViewer`, `task-detail.tsx:357`, `:405`; the phrase reads as the inverse); `:179` "The `multi_workspace_enabled` flag … controls how goal links are resolved" (softened from slice4's invented condition; the flag is passed to `require_active_goal_link`, `tasks/public.py:617-619`, it does not pick a resolution path).

Checked and correct (examples): checkbox `disabled={isAdminViewer || toggleMutation.isPending}` (`task-list.tsx:184`), all 29 table rows (decorators in the four route files), `get_active_account` (`core/auth/public.py:57-109`), sweep (at most 4, ordered by `next_attempt_at`, purges succeeded/expired, `deletion_worker.py:166-202`), eight erasure stages (`deletion_cleanup.py:200-239`), config constants (`routes.py:67,176-178`, `deletion_routes.py:31-33`, `goals/public.py:114-115`), diagram edges (goals↔tasks lazy imports, tasks→auth `Owner`, web goals→web tasks via `goals/types.ts:3`).

Broken text: Sources lines `:77`, `:81`, `:85`, `:89`, `:93` are shifted one paragraph down (the sign-in paragraph `:79` carries the Google routes, the Google paragraph `:83` carries `deletion_routes.py`, the deletion paragraph `:87` carries goal routes, the goal paragraph `:91` carries task routes). Diagram node labels `apps/web/modules/*` lack `src/` (as slice4).

### component--core-auth.md (n 135: C 127 / W 4 / V 4)

One unit removed (meta, `core/auth/__init__.py` line); see Task 3.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :34 and :135 | "`core/auth/public.py` is the only place that reads or writes sign-in sessions" (same claim twice; counted once per line, :34 and :135) | `AuthSession` is written in `core/auth/routes.py:414` (login `session.add`), `:676-688` (change_password delete+add), `:1196` (logout delete); `dependencies.py:116,132` (read, `last_seen_at` write); `deletion_routes.py:127`; `deletion_worker.py:40`. The docstring `public.py:3` says persistence is private *to the package*. The page itself contradicts it at `:150`. |
| :55 | "`core/auth/routes.py` … Its key symbols include … `is_instance_operator`, `derive_key`, `revalidate_account_session`, … `erase_account_data`, `authorize_account_erasure`, … `process_account_deletion`, `recover_account_deletions`, `recover_bootstrap_account_in_uow`, `AccountSessionRef.__post_init__`" | 14 of the 20 names do not occur in `routes.py` at all (grep count 0); they are defined in `dependencies.py`, `public.py`, `deletion_cleanup.py`, `deletion_service.py`, `deletion_routes.py`, `deletion_worker.py`, `recovery.py`, `schemas.py`. The component's symbol list was pinned on its main file. |
| :197 | "`_google_link_branch` … returns `None` and rolls back when the transaction's `owner_id` is not an integer, …, when the owner lock cannot be taken, …" | `routes.py:942-944` returns `None` with no rollback for a non-int id (docstring `:938-940` says so); a busy owner lock raises 409 via `_raise_if_owner_lock_busy` (`:432-440`, `:466-468`); only a missing owner row returns `None` (`:953-956`). Slice4 W #8, unchanged in substance. |

V: `:154` "updates `identity.email` when it differs" (assignment is unconditional, `routes.py:978-979`); `:158` "The diagram below shows…" (meta); `:173` "Finalization … deletes the owner" (account 1 is kept as tombstone, `deletion_worker.py:42-49`; slice4 V, unchanged); `:203` "`process_account_deletion` checks the operation before each step" (the checkpoint check at `deletion_worker.py:106-119` runs after the stage call, before the checkpoint write).

Fixed vs slice4: `:150` "`_account_session` refreshes `last_seen_at` only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`" is true (`dependencies.py:131-133`); it still omits the outer `session_idle_hours` condition (`:124-126`) but no longer claims an unconditional write.

Checked and correct (examples): `_allow_attempt` thresholds 5 / 20-except-login (`routes.py:167`), `_login_precheck` (`:200-205`), CSRF window (`dependencies.py:63-77`), `normalize_account_email` (`public.py:22-38`), `_consume_google_state` 256 chars / 2 s / 503 (`routes.py:996-1015`), accept-deletion guards and effects (`deletion_routes.py:100-133`), database stage 16 tables `{"table": index}` (`deletion_cleanup.py:115-151`), 18-row route table, diagram (7 edges).

Broken text: `:91-92` empty paragraph followed by an orphan `Sources: core/auth/__init__.py:1-1` (the removed meta sentence was the only text it covered).

### component--modules-tasks.md (n 124: C 109 / W 5 / V 10)

Two units removed (1 meta, 1 identifier); see Task 3.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :40 | "`export_page` returns paginated export pages and checks fences through `validate_export_fences`." | `modules/tasks/public.py:142-208` never calls `validate_export_fences` (`:211-262`); the two are separate entry points. Slice4 W #6, reworded ("checks … through" instead of "calls", so the call-pair check did not fire). |
| :43 | "The write path starts with `create_task_in_uow`, which creates tasks and reconciles goal links." | `public.py:390-445` validates references, adds and flushes; reconcile is in `create_task` `:465-474`. Slice4 W #7, same words. The page states it right at `:120`. |
| :144 | "In `list_tasks`, an unknown or invalid timezone name raises `ZoneInfoNotFoundError` or `ValueError`." | `public.py:744-747` catches `(ZoneInfoNotFoundError, ValueError)` and raises `ValueError("timezone must be a valid IANA timezone")`; `ZoneInfoNotFoundError` never escapes. |
| :153 | "`_task_goal_locator` raises when the goal locator is empty and no matching goal exists." | `public.py:537-545` raises `TaskMissing` when no live *task* exists; no goal lookup happens there. |
| :162 | "The export fence check, `validate_export_fences`, does not raise." | `public.py:224-225` raises `ValueError` for a foreign owner, wrong `record_kind` or more than 100 fences. Slice4 had this scoped correctly; the scope was lost again. |

V: `:21` and `:30` "`TaskService` … that routes, agent tools, and the goals module call" and `:43` "`TaskService` … gives callers a single service entry point" (`TaskService`, `public.py:997`, has no caller anywhere, tests included; routes and tools call module functions); `:24` navigation sentence; `:52`, `:106` "The table below…" (meta); `:98` "does not include `deleted_at`, so tombstoned rows never reach the client" (invented causation; the server filters, `public.py:742`); `:102` "This module performs no I/O" (slice4 V, unchanged); `:156` "a `goal_id` that is `None` when no live task matches" (garbled restatement of the missing-task check, `:792-800`); `:162` "the fence count … differs" (only the snapshot count is compared, `:236-239`).

Fixed vs slice4: `:120` "`_task_goal_locator` reads `goal_id` without locking so that goal locks can be taken before the task row" now sits under `create_task`/update, not `list_tasks` (slice4 W #5). Events paragraph `:76` stays correct (declared only, `descriptor.py:25`).

Checked and correct (examples): schema limits (`schemas.py:18-81`, `:113-141`, `:166-167`), `_call` order 404/409/422 (`routes.py:39-60`), tools → facade calls (`tools.py:45,57,76,88`), `detach_goal_tasks` (`public.py:968-994`), bulk limits (`:869-870`, `:916-917`, `:942-965`), `_admit_seed` (`seed.py:21-26`), `ensure_demo_tasks` (`seed.py:106-150`).

### component--modules-goals.md (n 104: C 99 / W 2 / V 3)

One clause removed (meta, "No key symbols are listed for it."); the kept clause `:48` "`modules/goals/__init__.py` is a one-line file." is true.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :85 | "The `GoalService` facade in `modules/goals/public.py` performs all goal reads and writes through an async SQLAlchemy session." | `GoalService` (`modules/goals/public.py:1126`) has no caller anywhere, tests included (`git grep`); routes call `public.list_goals/create_goal/…` (`routes.py:77,97,113,134,156,178`). Slice4 W #1, moved here from architecture. |
| :101 | "`_get` is used only by tests." | `_get` is the handler registered for the `goals.get` agent tool (`modules/goals/tools.py:205-214`); the page's own bullet `:36` lists `goals.get`. The test-only writer hint fired because the only *direct call* is `tests/unit/modules/goals/test_scope.py:119`; registration passes `_get` as a value. |

V: `:25` "depends on the core and auth layers for identity and session handling" (goals imports `core.workspaces`, `core.realtime`, `core.export_pages`; no `core.auth` import in `modules/goals/*.py`) and the navigation sentence; `:85` "The table below lists…" (meta).

Checked and correct (examples): `lock_owned_goal_links` (`public.py:424-450`), `reconcile_task_milestone` bounds (`:497-534`), `create_goal` guards (`:549-552`), `update_goal`/`delete_goal` fencing (`:656-672`, `:809-820`), plan-acceptance guards (`:867-1074`, 1000 manifests, 100 references, `task_index`, `content_hash`), all schema bounds (`schemas.py:25-278`), export runtime checks for both modules and "returns an error rather than throwing" on snapshot count (`goals/public.py:239-250`, `tasks/public.py:224-243`; this page gets right what the tasks page `:162` gets wrong), seed (`seed.py:18-32`, `:104-158`).

### key_flows.md (n 154: C 142 / W 4 / V 8)

One unit removed (meta, "Each row names the handler that starts the flow."). Two tail cuts flagged; the final page equals the pre-check text and ends on a complete diagram, so nothing broken is visible at the tail. Whether a later section was lost cannot be checked (tails not saved).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :103 | "`create_task_in_uow` first checks for an existing `Task` with `session.scalar`, then adds the new task." | The existence check runs only when an `idempotency_key` is passed (`modules/tasks/public.py:409-426`); `create_task` passes none (`:461-463`), so the normal create path adds without a check. Conditional read stated as unconditional. |
| :111 | "On each request, `auth_session` reads the `AuthSession`, and its CSRF hash is updated." | `auth_session` is the `GET /api/v1/auth/session` route (`core/auth/routes.py:1153-1183`), not a per-request hook, and it rotates `csrf_hash` only when the current CSRF cookie is not valid (`:1166-1181`). |
| :194 | "Goal progress is calculated, not entered by hand." | `manual_progress` lets the owner set `progress` directly (`modules/goals/public.py:710-714`, `schemas.py` `progress` field 0-100); the page itself says "unless progress is set manually" at `:107`. |
| :202 | "`create_task_in_uow` and the update path validate entity and goal references and reconcile the linked goals." | `create_task_in_uow` does not reconcile (`public.py:390-445`); reconcile is in `create_task` `:465-474` and `update_task` `:643-651`. Same root as tasks `:43` (slice4 W #7). |

V: `:38` two meta sentences ("Each flow is described in the order it runs…", "Read the sections in that order…"); `:44` first sentence repeats `:34` almost word for word; `:48` "The table below lists…"; `:111` "Before admission, `lock_account_admission` locks the owner and session rows" (its callers are `core/workspaces/access.py:273`, `core/workspaces/public.py:112`, `modules/settings/_settings/common.py:231`, not sign-in); sequence edge `:140` "finalize_account_erasure (delete … Owner)" and `:146` "deletes the `Owner`" (account 1 tombstone, contradicted by `:218` on the same page; slice4 V); `:146` "`recover_account_deletions` … removes them once they are complete" (removes succeeded rows only after `expires_at`, `deletion_worker.py:173-184`).

Fixed vs slice4: `:111` `last_seen_at` now carries its throttle condition (slice4 W #2 at key_flows:92). `:186` "`list_tasks` raises `ValueError` for an invalid IANA timezone" is right (contrast tasks `:144`).

Checked and correct (examples): both endpoint tables (29 rows), reconcile (`goals/public.py:486-537`), deletion accept effects (`deletion_routes.py:117-128`), client fallback to `readAccountDeletionStatus` (`deletion-api.ts:40-61`), `_lock_auth_session` 409/401 (`routes.py:432-493`), `_require_recent_reauthentication` 5 min (`:425-430`), `_calculate_progress` (`goals/public.py:296-302`), finalizer order and account-1 tombstone (`deletion_worker.py:18-57`), `AcceptError` (`proposal-review.tsx:99-144`), finalizer diagram (8 edges).

Broken text: `:204` Sources for the task-writes paragraph cite `tasks/public.py:142-208` and `:211-262` (the export functions); `:30`, `:32`, `:36`, `:40` carry whole-file citations (`routes.py:1-1277`, `proposal-review.tsx:1-436`, `goals/public.py:1-1262`) produced by mapping the model's `[C1]`, `[Entry Points]`, `[Main Flows]` labels to files.

### overview.md (n 67: C 60 / W 0 / V 7)

Three meta units removed (two whole, one clause). Tail cut and empty-retry flagged; the page ends on a complete paragraph (`:119`).

V: `:24` "This page introduces…" and "The available material does not include build or run commands…" (meta; "available material" is not in the meta patterns); `:30` "The web side is also described as modular…" and "The available material does not list the exact top-level web folders." (the second is what the clause-level removal left; still meta); `:35` "…are listed below."; `:60` "The tables below list…"; `:116` navigation sentence.

Gap (not scored): the goal/task table `:90-94` has List, Create and View rows only; Update, Delete and accept-plan are missing although the section says "list each route".

Checked and correct: the 12-row constant table (incl. goals `erasure_order` 60, `descriptor.py:39`), SHA-256 token digests (`dependencies.py:44-46`, `routes.py:404-408`), sweep every 30 s, all route rows, `account_deletion_status` (`deletion_routes.py:136-156`), `csrf` HTTP-only cookie (`routes.py:286-291`, `:105`), goals `_call` codes (`goals/routes.py:38-59`).

### configuration.md (n 28: C 25 / W 1 / V 2)

Seven meta units removed (five whole, two clauses).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :75 | "It has no build scripts, container definitions, CI configuration, or deployment steps, so this section cannot describe how the repository is built or deployed." | Created by the removal: the cut sentence "The provided context does not include build or deployment material." was the antecedent of "It"; the survivor now reads as a statement about the repository, which has `Makefile`, `docker/*.Dockerfile`, ten `docker-compose*.yml` files and `.github/workflows/ci.yml`. |

V: `:30` navigation sentence; `:81` "The settings that most likely vary by environment are…" (speculation, no source).

Fixed vs slice4: the descriptor rows `:52-55` now read "`enabled` (goals descriptor)", "`id` (tasks descriptor)" with real values; the invented `goals.enabled` / `tasks.id` / `tasks.version` notation is gone from all 15 pages (grep), and no row has an em-dash value. All 16 table rows and the 5 settings bullets check out (`dependencies.py:18-20,49-51,109-146`, `routes.py:67,176-178`, `deletion_routes.py:31-55`, `goals/erasure.py:12-14`, `goals/tools.py:65`, `descriptor.py` files).

Broken text: `:77` Sources line was `[context:none]` before the checks and was mapped to `core/auth/service.py:1-32` and both descriptors, none of which supports the sentence.

### component--apps-web-modules-account.md (n 64: C 57 / W 3 / V 4)

One meta unit removed ("The context lists only these outbound calls…").

W:
| Line | Statement | Source evidence |
|---|---|---|
| :58 | "This component calls four backend HTTP endpoints." | The module calls ten: the four in the table plus `GET …/deletion-preview` (`account-deletion.tsx:146`), `GET …/deletion-status` (`deletion-api.ts:18`), `GET …/google/status`, `POST …/reauthenticate` (twice), `POST …/google/start`, `POST …/google/unlink` (`google-link.tsx:110-133`). The count is the size of the fact list the writer was given. |
| :93 | "The preferences dialog rejects stale state before it reloads. In `createReloadActions.discardAndReload`, a `!latest` condition returns an error…" (first sentence) | `latest` is `null` only when the reload request failed (`preferences-dialog.tsx:636-643`, `catch { latest = null }`); it then sets `reloadError`. Staleness is the separate `isReloadCurrent(attempt)` check (`:639`). |
| :97 | "The same `!latest` guard in `createReloadActions.retryLoad` also returns an error, so a retry does not apply a result that is no longer current." | Same code shape `:662-669`: `!latest` means the retry failed; "no longer current" is `isReloadCurrent` at `:666`. The guard condition was given a meaning it does not have. |

V: `:28` navigation sentence; `:69` "the intro view, which calls `AccountDeletionIntro`" (the intro view *is* `AccountDeletionIntro`, and it holds a download link, not a call); `:83`, `:87` "The snippet does not show…" (meta that names the writer's input; survives because "snippet" is not in the patterns).

Checked and correct (examples): `GoogleLinkControls` render/disable logic and error key mapping (`google-link.tsx:53-97`), `index.ts` seven re-exports, `maxLength` 128 (`account-deletion.tsx:102`) and 80 (`preferences-dialog.tsx:258`), 12-char rule (`change-password-dialog.tsx:71-73`), `password.mismatch` (`:134`), `readAccountDeletionStatus` throw (`deletion-api.ts:19`), status alert / 404 `noReceipt` / retry button (`deletion-status.tsx:66-85`), `skin-picker.css` header comment.

### component--apps-web-modules-goals.md (n 64: C 61 / W 0 / V 3)

One meta unit removed ("The provided context shows no endpoints…").

V: `:26` navigation sentence; `:82` "The table below lists…"; `:97` "the page does not write against a revision it has not seen" (inference beyond `goal-current-review.tsx`, which only calls `onAccept`).

Checked and correct (examples): `index.ts`/`public-api.ts` exports, `asciiProgressBar` clamp (`goal-progress-bar.ts:10-14`), `GoalList` keyword filters and ID mode (`goal-list.tsx:144-186`), six endpoints (`fetchGoalsByIds` reuses `getGoal`, `api.ts:22-41`), title `required maxLength={500}` (`goal-form.tsx:171`), milestone add guard (`:55-87`, `:390-393`), progress 0-100 when manual (`:215-222`), `proposalDeadlinesAreValid` (`proposal-review.tsx:303-307`), `GoalReadStatus` and `AcceptError` (`:99-144`, `:280-301`), the three `refreshCurrentGoal` variants (`goal-detail.tsx:355-366`, `proposal-review.tsx:366-377`, `goal-form.tsx:375-387`). Minor notation slip, counted C: `:111` writes `max_length=500` (Pydantic spelling) for the JSX `maxLength={500}`.

### component--apps-web-modules-tasks.md (n 65: C 59 / W 1 / V 5)

Two clause-level meta removals ("so this page does not describe how a stale revision is rejected", "so this page does not describe one"); the kept halves are still meta (`:92`, `:96`).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :102 | "The guard returns early with an error when `canSave` is false, when `mutation.isPending` is true, when the trimmed title is empty, or when a due instant … does not end with a `Z` or a `±HH:MM` offset." | `task-form.tsx:285-289` is a bare `return;`; no error is set. The visible message for a bad instant comes from the separate field alert (`:108-110`). A guard fact ("returns") was rendered as "returns … with an error". |

V: `:24` "each with its own UI, service facade, and API wrapper" (web packages have no service facade); `:88` "links each task to its owner, goals, and workspaces through association relations" (foreign keys only, no `relationship()`, `modules/tasks/models.py:61-75`; slice3 V wording is back); `:92` "The sources do not show the exact comparison logic." and `:96` "The sources do not show a client-side store or cache." (clause-removal leftovers, still meta); `:119` "The following table summarizes…".

Fixed vs slice4: `:36` "Administrator viewers get a read-only view" has the right polarity (`task-detail.tsx:357`, `:405`).

Checked and correct (examples): views and 100-item caps (`task-list.tsx:40-60`, `:285-302`), `useTaskToggle` 409 reload (`:345-373`), `useTaskSaveMutation` revision and three cache invalidations (`task-form.tsx:213-219`), `fetchTasks` truthy-key copy (`api.ts:3-30`), batch lookup 100/4 (`api.ts:38-56`), field limits 500/10000 and offset pattern (`task-form.tsx:54-58`, `:106-108`), `TaskReadStatus`, `TaskDeleteError` and both `refreshCurrentTask` (`task-detail.tsx:115-206`, `:311-322`, `task-form.tsx:269-281`).

### Index pages (5 pages, n 10: C 10 / W 0 / V 0)

`index--overview`, `index--architecture`, `index--components` (6 bullets), `index--flows`, `index--operations`: one-line summaries, all consistent with the code.

### Totals (Task 1)

| Page | n | C | W | V |
|---|---|---|---|---|
| architecture | 123 | 112 | 1 | 10 |
| component--core-auth | 135 | 127 | 4 | 4 |
| component--modules-tasks | 124 | 109 | 5 | 10 |
| component--modules-goals | 104 | 99 | 2 | 3 |
| key_flows | 154 | 142 | 4 | 8 |
| overview | 67 | 60 | 0 | 7 |
| configuration | 28 | 25 | 1 | 2 |
| component--apps-web-modules-account | 64 | 57 | 3 | 4 |
| component--apps-web-modules-goals | 64 | 61 | 0 | 3 |
| component--apps-web-modules-tasks | 65 | 59 | 1 | 5 |
| 5 index pages | 10 | 10 | 0 | 0 |
| **All 15 pages** | **938** | **861 (91.8%)** | **21 (2.2%)** | **56 (6.0%)** |

Comparison with slice4. Slice4 scored only three pages; same three pages now:

| Set | n | C | W | V (slice4 U+V) |
|---|---|---|---|---|
| slice4 (arch, core-auth, modules-tasks) | 395 | 363 (91.9%) | 8 (2.0%) | 24 (6.1%) |
| slice7 (same three pages) | 382 | 348 (91.1%) | 10 (2.6%) | 24 (6.3%) |
| slice7 (all 15 pages) | 938 | 861 (91.8%) | 21 (2.2%) | 56 (6.0%) |

Reading: on the comparable set the W rate did not drop (8 → 10). Three slice4 W are fixed, but four survive and six new W appeared on those pages (four-route-module count, `public.py` "only place" ×2, routes.py key-symbol list, `ZoneInfoNotFoundError`, `_task_goal_locator` target, "does not raise"); none of the new ones was in slice4's text (grep). The other twelve pages add 11 W at a lower density (1.9%). No invented dotted identifier, em-dash cell, half sentence or dangling "via" remains on any page.

## Task 2: status of slice4's 8 W

| # | slice4 W | Status | Where now |
|---|---|---|---|
| 1 | arch:173 `GoalService` presented as the goal write path | STILL WRONG (moved) | gone from architecture; `component--modules-goals.md:85` "The `GoalService` facade … performs all goal reads and writes". No caller anywhere (`goals/public.py:1126`). |
| 2 | arch:201 reversed `isAdminViewer` polarity | FIXED | `architecture.md:176` "disabled for administrator viewers and while a toggle mutation is pending"; `component--apps-web-modules-tasks.md:36` "Administrator viewers get a read-only view". Residue V: arch:176 "guarded for non-admin viewers". |
| 3 | arch:212 invented `multi_workspace_enabled` gating condition | VAGUE | `architecture.md:179` "passed through each call, which controls how goal links are resolved" (no longer a gate, still an invented role). |
| 4 | core-auth:161 `last_seen_at` updated on every request | FIXED | `component--core-auth.md:150`, `key_flows.md:111`: "only when the stored value is older than `_LAST_SEEN_TOUCH_SECONDS`" (`dependencies.py:131-133`); outer `session_idle_hours` condition still omitted. |
| 5 | core-auth:221 `_google_link_branch` over-general outcome list | STILL WRONG | `component--core-auth.md:197` (non-int id returns without rollback; busy lock raises 409). |
| 6 | tasks:56 `export_page` validates fences | STILL WRONG | `component--modules-tasks.md:40` "checks fences through `validate_export_fences`". |
| 7 | tasks:57 `create_task_in_uow` reconciles goal links | STILL WRONG | `component--modules-tasks.md:43` (same words) and `key_flows.md:202`. |
| 8 | tasks:128 `list_tasks` reads through `_task_goal_locator` | FIXED | `component--modules-tasks.md:120` attaches the unlocked read to the write path correctly. |

Counts: fixed 3, still wrong 4, removed 0, vague 1.

## Task 3: removal check

All 19 `removed_units` were compared with `pre_check_pages` and the source.

| # | Page | Check | Removed text (short) | Right or wrong to remove | Side effect |
|---|---|---|---|---|---|
| 1 | overview | meta (clause) | "this page does not name them." | right (meta) | kept half "The available material does not list the exact top-level web folders." is still meta |
| 2 | overview | meta | "The provided context does not include build commands…" | right | none; but the same claim survives at `:24` as "The available material does not include build or run commands" |
| 3 | overview | meta | "The context does not name the web UI framework…" | right | none |
| 4 | core-auth | meta | "`core/auth/__init__.py` is a one-line file with no key symbols listed in the context." | right (meta-dominant; the trivial true fact "one-line file" went with it; goals kept the same fact via clause removal) | orphan `Sources: core/auth/__init__.py:1-1` after an empty paragraph (`:91-92`) |
| 5 | modules-goals | meta (clause) | "No key symbols are listed for it." | right | none; true half kept |
| 6 | modules-tasks | meta | "This page describes only the backend tasks package, not the web UI." | right (scope note) | none |
| 7 | modules-tasks | identifier | "Each is registered as a `contract.http.provides` entry and mapped to a handler in `modules/tasks/routes.py`." | right: `contract.http.provides` occurs nowhere in the repo (generator fact-kind leaked as a name) | the true half "mapped to a handler in routes.py" was lost; the table below still carries it |
| 8 | web account | meta | "The context lists only these outbound calls…" | right | the preceding wrong count "four endpoints" (`:58`) now stands without its hedge; it was wrong before removal too |
| 9 | web goals | meta | "The provided context shows no endpoints, events, or calls that this component exposes." | right | none |
| 10 | web tasks | meta (clause) | "so this page does not describe how a stale revision is rejected." | right | kept half is still meta (`:92`) |
| 11 | web tasks | meta (clause) | "so this page does not describe one." | right | kept half is still meta (`:96`) |
| 12 | key_flows | meta | "Each row names the handler that starts the flow." | right | none |
| 13 | configuration | meta | "It also notes where the provided material does not cover build…" | right | none |
| 14 | configuration | meta | "The table below lists each module-level configuration value that appears in the provided context…" | right | none |
| 15 | configuration | meta | "Settings read from the application `settings` object are listed separately because the context does not give their defaults." | right | none |
| 16 | configuration | meta (clause) | "the provided context does not give their defaults:" | right | kept half "The following values are read from settings…" reads fine |
| 17 | configuration | meta | "The provided context does not include build or deployment material." | right on its own, but harmful | the next sentence "It has no build scripts, container definitions, CI configuration…" lost its antecedent and now states a falsehood about the repository (scored W, `configuration.md:75`) |
| 18 | configuration | meta | "The provided context does not name any deployment environments…" | right | none |
| 19 | configuration | meta | "Their values are not given in the context." | right | none |

False removals (true, useful fact removed as if wrong): **0**. Collateral: 1 removal created a W (#17), 1 left an orphan Sources line (#4), 4 clause removals left meta halves (#1, #10, #11, plus #2's twin at overview `:24` that the patterns missed), 2 true half-facts lost with their unit (#4, #7).

Truncated tails: `truncated_tails` is the integer 4, not a list, so the cut text is not available; the claim "check `truncated_tails` for lost real content" cannot be done directly. What can be checked: on the three flagged pages (overview, architecture, key_flows) the final page equals `pre_check_pages`, and each ends on a complete sentence or a closed diagram; no half sentence, open table or open code fence anywhere (grep). So the cut-back works; any content lost after the cut is unmeasured. One gap that may come from the overview retry: the goal/task route table `overview.md:90-94` stops after View (no Update, Delete, accept-plan rows).

## Task 4: the 6 citation-name problems

| Cite | Sentence | Claim | Cited range | Verdict |
|---|---|---|---|---|
| `dependencies.py:117-118` | core-auth `:188` "throws when the token is empty" | correct (`:117-118` `if not token: raise 401`) | right lines | checker artifact |
| `dependencies.py:121-122` | "no session row exists or the row has expired" | correct (`:121-122`) | right lines | checker artifact |
| `dependencies.py:129-130` | "idle longer than the configured idle hours" | correct (`:129-130`) | right lines | checker artifact |
| `dependencies.py:139-140` | "the account no longer exists" | correct in substance (`:139-140` `if account is None: raise`; also covers disabled/incomplete) | right lines | checker artifact |
| `deletion_worker.py:113-119` | core-auth `:203` "throws when the operation is missing, or when its phase, cursor, or status does not match" | correct (`:113-119`) | right lines | checker artifact |
| `deletion_worker.py:102-103` | "when the database backend PID does not match" | correct (`:102-103`) | right lines | checker artifact |

All six claims are right and every cite points at exactly the lines of its clause. The names the checker wanted (`_account_session`, `_current_session`, `is_instance_operator`; `process_account_deletion`, `account_id`, `workspace_id`) belong to the whole paragraph: `_current_session` and `is_instance_operator` are in the *next* sentence of `:188`, and `account_id`/`workspace_id` in the *next* clause of `:203`. Slice7 writes one inline cite per clause in these Error Handling paragraphs (slice6 did not), so a paragraph-level name set meets clause-level ranges. Not a regression in accuracy; a checker granularity problem. (Separately, `:203` "checks the operation before each step" is V: the check runs after the stage call.)

## Task 5: broken text

| # | Where | What |
|---|---|---|
| 1 | architecture `:30` | Sources line contains model prose: "`[modules/goals/public.py:1-1125]` is not a valid label, so the layout is grounded in:" (range invented; file has 1262 lines). |
| 2 | architecture `:77-93` | Five Sources lines shifted one paragraph down (each paragraph carries the next paragraph's route cites). |
| 3 | architecture `:75` | Internal label leaked: "is in table:http_endpoints". |
| 4 | core-auth `:91-92` | Empty paragraph plus orphan Sources line (removal #4). |
| 5 | configuration `:75` | Dangling "It" after removal #17 (also scored W). |
| 6 | configuration `:77` | Sources was `[context:none]`; now maps to `service.py:1-32` and both descriptors, which say nothing about build. |
| 7 | key_flows `:204` | Sources for the task-writes paragraph cite the export functions (`tasks/public.py:142-208`, `:211-262`). |
| 8 | key_flows `:30-40` | Whole-file citations (`routes.py:1-1277` etc.) generated from the model's `[C1]`, `[Entry Points]`, `[Main Flows]` labels. |
| 9 | overview `:24`, `:30`; web tasks `:92`, `:96`; account `:83`, `:87` | Meta survivors: "The available material…", "The sources do not show…", "The snippet does not show…". |
| 10 | key_flows `:34` / `:44` | Near-duplicate sentence (exact-duplicate drop does not catch it). |
| 11 | all diagram labels | `apps/web/modules/*` without `src/` (generator component label). |

Not found anywhere (grep of all 15 pages): half sentences, dangling "via", em-dash or empty table cells (the slice4 `tasks.id` cell is now "`id` (tasks descriptor) | `tasks`"), rewritten spans (`rewritten_units` is empty, so neither the fact-key rewrite nor the last-segment rule fired in this run), invented dotted names (`goals.enabled`, `tasks.version`, `contract.http.provides` all gone). Catalogue i18n keys on the web pages are code spans and all exist in `apps/web/locales/en-us/*.json` (checked 12).

## Task 6: remaining W by cause, with a code rule

| Cause | n | Items | Code rule that would prevent it |
|---|---|---|---|
| Guard / exception semantics misread | 7 | core-auth:197, tasks:144, tasks:153, tasks:162, account:93, account:97, web-tasks:102 | Split: (a) tasks:144 — "raises E" requires E in a `raise` in the function body, not only in an `except` tuple (sound). (b) tasks:162 — "does not raise" is dropped when the function body contains any `raise` (sound). (c) web-tasks:102 — guard facts carry the body kind (`bare return` / `return value` / `set*Error`); the writer may say "with an error" only for the latter (sound, fact level). (d) core-auth:197 — guard facts with per-branch effect (`rollback` yes/no, `raise`/`return None`) would let a list check fire; otherwise no sound rule. (e) tasks:153, account:93/97 — the meaning given to a condition (`!latest` = stale, missing task = missing goal): no sound rule. |
| Work credited to the wrong function (caller/callee) | 3 | tasks:40, tasks:43, key_flows:202 | Extend the call-pair check beyond "X calls Y" to "X … through/via/using Y" and to verb→callee families ("reconciles" ⇒ some `reconcile_*` callee, "validates fences" ⇒ `validate_export_fences`); no edge in the 503-edge graph ⇒ drop the clause. Sound for these three. |
| Exclusivity claim from a docstring ("only place") | 2 | core-auth:34, core-auth:135 | "only/all … reads or writes `M`" ⇒ scan write facts for `M` (`session.add(M)`, `delete(M)`, attribute writes); any hit outside the named file ⇒ drop. Sound. |
| Count from a partial fact list | 2 | arch:75 (three route modules), account:58 (four endpoints) | Recompute numbers next to "endpoints/route modules/tools" from the contract table (distinct `APIRouter` files; all `apiRequest` paths in the component) and replace the number. Sound. |
| Conditional stated as unconditional (reads, route triggers) | 2 | key_flows:103, key_flows:111 | Attach the enclosing `if` to read/check facts as the write-condition hint already does for writes (`if idempotency_key is not None`, `if csrf_is_current … else`); forbid "on each request" with a route handler as subject. Sound at fact level. |
| Component symbol list pinned on one file | 1 | core-auth:55 | For "`F` … key symbols include [list]", keep only names that occur in `F` (grep). Sound. |
| Facade with no caller presented as the access path | 1 | goals:85 | A class/function with zero callers and zero value references cannot be the subject of "performs/handles all …"; rewrite to "defines … (no callers found)". Sound with the call graph. |
| Test-only hint misfire | 1 | goals:101 | Count value references (registration `add(..., _get)`, USES edges) as callers before emitting "used only by tests". Sound. |
| Removal left a pronoun without antecedent | 1 | configuration:75 | After removing a unit, if the next kept unit in the paragraph starts with It/This/They/These/Those, remove it too (or the paragraph). Sound. |
| Over-general summary contradicted on the same page | 1 | key_flows:194 | No sound rule (an intra-page contradiction check against `manual_progress` would need a model). |

Of 21 W, 16 have a sound code rule, 1 more (core-auth:197) needs branch-effect guard facts first, and 4 (tasks:153, account:93, account:97, key_flows:194) have no sound rule.

## Status of the fixes listed for this run

| Fix | Observed effect |
|---|---|
| prompt cap 8000 | not observable in the outputs |
| dotted-name checks | works: no invented dotted name left; `contract.http.provides` removed |
| meta and clause-level removal | works on its patterns; misses "available material", "sources do not show", "snippet does not show", "This page introduces", "The table below"; one removal (#17) created a W |
| exact-duplicate drop | no exact duplicates left; near-duplicates (key_flows `:34`/`:44`) pass |
| continuation + cut back after truncation | no broken tail on the 3 flagged pages; lost content unmeasurable because tails are stored as a count |
| fact-key rewrites instead of removals | did not fire (`rewritten_units` empty); fact-key residue remains ("sourced from the guard", arch `:170`) |
| last real segment for rewritten spans | not exercised (0 rewrites) |
| catalogue i18n keys as code spans | works; 12 keys checked, all real |
| writer hints: write conditions | works for `last_seen_at`; not applied to reads/checks (key_flows `:103`, `:111`) |
| writer hints: disabled expressions | works (`isAdminViewer` polarity right on both pages) |
| writer hints: test-only callers | misfires on a registered handler (goals `:101`) |
| call-pair check | no "X calls Y" error left; paraphrases ("checks … through", "which … reconciles") pass |

## What could not be checked

- The truncated tails themselves (only their count is stored).
- Rendered UI and runtime behaviour.
- Counts are by hand, about ±5%.
