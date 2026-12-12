# Accuracy audit, developer pages slice8 (design wiki)

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c` (working tree has 3 modified scripts outside the slice; not used).
Pages: `slice8-design_pages/` (15 pages, model `claude-haiku-5-5`, engine v2, comprehensive, included dirs tasks/goals/auth/account/en-us).
Method: as in `accuracy-audit-developer-slice7.md`. Unit = one sentence, table row or Mermaid edge. Headings, code blocks, file lists and Sources lines are not units. C correct, W wrong (contradicted by source), V vague or unverifiable (includes meta text, near-duplicates and broken text). Counts by hand, about ±5%.
Audit date: 2026-12-11. Read only. No `.env` read. No page or repo changed. This file is the only output; it is written page by page (a stopped session leaves the pages done so far).

Generator facts (from `slice8-design_run_report.json`): `removed` = identifiers 2, meta_lines 27, diagram_edges 0; `removed_units_total` 43 (checks: meta 27, sources 4, duplicate 5, count 2, identifier 2, label 1, raise 1, trigger 1; `count` entries are rewrites, not removals); `rewritten_units` empty; `truncated_tails` is now a list with 1 entry (overview, a cut Sources line); issues: overview `tail_cut`, web goals `retried_repetition` ×2. Citations: 991, file/range/names 100 %.

Line numbers below are lines in `slice8-design_pages/<page>.md`.

## Task 1: page-by-page scoring

### architecture.md (n 152: C 140 / W 2 / V 10)

Removals: 7 meta/duplicate/label/identifier units (see Task 3). The page was rewritten since slice7 (new sections on dependencies, persistence, guards); the five duplicate removals dropped the *first* occurrence of each sentence (Purpose and Scope) and kept the later one (Components / Dependencies), so no content is lost.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :78 | "`AccountDeletionIntro` reads `/api/v1/exports/json` to preview the deletion." | `account-deletion.tsx:52` is a download link (`<a href="/api/v1/exports/json" download=…>`, the data export); the preview is `GET /api/v1/auth/account/deletion-preview` (`account-deletion.tsx:146`). |
| :152 | "Session persistence is private to `core/auth`, and other code reaches it only through the public interface …" | `apps/worker/main.py:31` imports `AuthSession` and deletes rows directly (`:475-487`); `core/system/routes.py:10` and `core/workspaces/routes.py:26` import the model. The docstring `core/auth/public.py:3` ("keeps AuthSession persistence private") is a design intent, not a fact. Exclusivity claim in a new wording ("private to … only through"), not caught by the Y8 exclusive rule; the contradicting files are outside the indexed slice. |

V: `:28` navigation sentence; `:36` "Because the dependency runs only over HTTP…" (antecedent "depend … only through HTTP routes" removed as duplicate; it now comes 40 lines later at `:75`); `:44` "It is not redrawn here." (dangling: its antecedent "The component diagram … shows these calls" was removed as identifier #14); `:89` "The HTTP endpoints … are grouped below by resource." (meta) and "The generated lists each route with its handler, so this section does not repeat that table." (broken by label removal #13, and false: the table is at `:115-145`); `:107` "AI-proposed plan" (unverifiable, as slice7); `:159` "The table below lists…"; `:199` "guarded for non-admin viewers" (as slice7, reads as the inverse of `!isAdminViewer`, `task-detail.tsx:357`, `:405`); `:202` "Agent tools are gated by configuration" (they are gated by `permissions=("tasks.write",)` on the tool definition, `tools.py:162`, not configuration); `:220` "This keeps workspace scoping consistent across modules." (inference).

Checked and correct (examples): lazy imports both ways (`goals/public.py:821-826`, `tasks/public.py:833-837`, reconcile only `if goal_id is not None`), `lock_account_lifecycle` order (`core/auth/public.py:300-349`), `_account_session` → `get_active_account` → `normalize_account_email`/`resolve_workspace_context` (`dependencies.py:109-146`, `public.py:55-109`), `reconcile_task_milestone` ≤ 2 goals `ValueError` (`goals/public.py:497-498`), all 29 table rows and the five grouped route paragraphs (decorators in `core/auth/routes.py`, `deletion_routes.py`, `goals/routes.py`, `tasks/routes.py`), guards `require_account`/`require_account_write` (`deletion_routes.py:62`, `:89`), observer-read/write dependencies (`goals/routes.py:32-35`, `tasks/routes.py:33-36`), `accept_plan` manifest and sorted entity locks (`goals/public.py:1066-1099`), `list_tasks` filter/order/cursor (`tasks/public.py:736-773`), `list_deadlines_within` (`goals/public.py:1221-1251`), `update_task` (`tasks/public.py:589-600`, `:657-665`), all constants (`routes.py:67,176-178`, `goals/public.py:114-115`, descriptors, erasure files), erasure stage list and `AccountErasureStageError(safe_code)` (`deletion_cleanup.py:48-54`), four diagram edges.

Fixed vs slice7: the five shifted Sources lines in the endpoint section are now aligned (`:93`, `:97`, `:101`, `:105`, `:109`, `:113` each cite their own paragraph's routes). The "29 HTTP endpoints across three route modules" sentence is not in this run's text at all (not in `pre_check_pages` either), so the count rule had nothing to fix here. No `[…] is not a valid label` prose in Sources lines. The `multi_workspace_enabled` sentence (`:220`) no longer claims a role in resolving goal links.

Broken text: `:36`, `:44`, `:89` (above). `:48` and `:50` have no Sources line of their own; their cites (`task-form.tsx:184`, `core/auth/public.py:300-349`) sit in the Sources line `:46` above them. Diagram labels `apps/web/modules/*` lack `src/` (as slice7).

### component--core-auth.md (n 147: C 136 / W 2 / V 9)

Removals: 3 meta units and 1 count rewrite (see Task 3).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :135 | "The auth layer persists its state in six tables: `owner`, `auth_session`, `google_identity`, and `account_deletion_operations`." | Created by the Y8 count rule (#19, "four tables → six tables"). `core/auth` has exactly four `__tablename__`s: `models.py:27,68,92`, `deletion_models.py:17`. The model's "four" was right; the sentence now contradicts its own list. |
| :235 | "`_google_link_branch` … returns `None` and rolls back when … the owner or auth session cannot be locked …" | `routes.py:954-956` returns `None` only when the owner row is missing; a busy owner lock raises 409 (`_raise_if_owner_lock_busy`, `:432-440`, `:466-468`), and `_lock_auth_session` raises 409/401 (`:475-493`), it never returns `None`. Slice7 W #5 narrowed: the non-int owner id case (which returns without rollback, `:942-944`) is no longer claimed. |

V: `:34` navigation sentence; `:98` "The table lists each endpoint…" (table intro); `:127` "Signing configuration is covered in [Configuration]" (navigation); `:131` "None are listed here." (dangling: meta removal #18 took the sentence that said what "none" refers to, events and outbound calls); `:139` "It has an association to `owner`" (foreign key only, `models.py:72-73`, no `relationship()`); `:159` "`auth_session` updates `csrf_hash`" (only when the CSRF cookie is not current, `routes.py:1166-1181`; condition dropped); `:179` "`authorize_account_erasure` and `receipt_operation` read the `AccountDeletionOperation` and the `Owner`" (`receipt_operation` reads the operation only, `deletion_service.py:42-46`); `:191` "`finalize_account_erasure` … deletes the `Owner`" (account 1 is kept as tombstone, `deletion_worker.py:42-49`; as slice7); `:210` "`_valid_csrf` returns an error outcome … in two cases" (it returns `False` in four: missing input, unparsable cookie, expiry window, signature mismatch, `dependencies.py:65-76`).

Checked and correct (examples): all 9 responsibility bullets (`_login_keys` `:181`, `_new_csrf` `:92`, `_issue_auth_session` `:800`, `set_receipt_cookie` HTTP-only `deletion_routes.py:42-55`, advisory lock `deletion_worker.py:61-76`, Argon2 dummy hash `service.py:6-31`), `deletion_auxiliary` checkpoint-then-SCAN cursor (`:54-72`), `recover_bootstrap_account_in_uow` (`recovery.py:16-81`), `_table_owner` `ValueError` (`deletion_cleanup.py:63-68`), sweep docstring facts (`deletion_worker.py:166-202`, `limit(4)`), `authenticated_session_ref` 401 (`public.py:183-204`), 18-row route table, guard layer (`dependencies.py:88-106`, `:147-200`; `require_account_write` docstring "carries no instance privilege"), `provision_bootstrap_account_in_uow` flush order (`public.py:41-54`), `change_password` off-loop hash and session rotation (`routes.py:676-688`), `_google_link_branch` add/update/verify/delete auth (`:976-991`), `accept_account_deletion` four raise sites (`deletion_routes.py:99-118`), worker raise sites (`deletion_worker.py:87-90`, `:102-103`), `_consume_google_state`, `normalize_account_email`.

Fixed vs slice7: the two "`core/auth/public.py` is the only place that reads or writes sign-in sessions" sentences (slice7 W, :34 and :135) are not in this run's text (not in `pre_check_pages` either; the exclusive rule logged no fire in this run). The same kind of claim reappears on architecture `:152` in a wording the rule does not match. The `core/auth/routes.py` key-symbol list with 14 foreign names (slice7 W :55) is not in this run's text. The `_account_session` `last_seen_at` sentence (`:159`) keeps its throttle condition. Orphan `Sources: core/auth/__init__.py:1-1` after an empty paragraph is gone: `:84` now carries a short true sentence ("is the package initializer") with its Sources line.

Broken text: `:131` (above).

### component--modules-tasks.md (n 126: C 114 / W 1 / V 11)

Removals: 2 meta units, 1 raise unit, 1 trigger unit (see Task 3). Both non-meta removals were true sentences.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :180 | "`_task_goal_locator` raises when the goal locator is missing and no live goal matches." | `modules/tasks/public.py:537-545` raises `TaskMissing` when no live *task* exists (docstring `:526-529`); no goal lookup happens there. Slice7 W tasks:153, same words. The page gets it right two sections earlier (`:143`). |

V: `:27` navigation sentence and "The text does not describe the function of the `apps/web` component…" (meta survivor: "The text does not describe" is not in the meta patterns); `:114` "association relations to the owner, goals, and workspaces" (foreign keys only, `models.py:61-75`; as slice7); `:117` "It declares no relations, so the browser holds a read-side copy and does not persist tasks itself" (inference); `:120` "The module's data effects are summarized below." (table intro); table row `:124` `create_task_in_uow` "read, then create" (the read runs only when an `idempotency_key` is passed, `public.py:409-426`; slice7 key_flows:103 in table form); `:137` "this tombstone is the only state transition the rule set records for `Task`" ("rule set" is generator vocabulary); `:165` "`TaskUpdate.instants_must_be_aware` applies the same timezone check…" (dangling "the same": its antecedent, the `TaskCreate.due_at_must_be_aware` sentence, was removed as trigger #23); `:171` "the routes map the resulting `ValidationError` to a client error" (`list_tasks` raises `ValueError`, `public.py:746-747`, mapped by `_call`; the `ValidationError` at `routes.py:99-107` comes from building `TaskFilter`); `:204` "Count and owner mismatches … return an error result" (an owner mismatch raises `ValueError`, `:224-225`; only a *missing* owner returns a result, `:226-229`) and "Its exit is a return, so the caller receives the result and nothing is thrown." (guard-exit hint text, reads as a contradiction of the first sentence).

Checked and correct (examples): all 8 responsibility bullets (tools `tools.py:168-224`: one read-only list tool, four approval-gated writes), facade symbol list (`public.py:62-139`, `:279`, `:390`, `:997`; every name is in `public.py`), `_current_entity_projection` (`:284-310`), seed (`seed.py:17-36`, `:106-150`), descriptor events declared only and module-level instance (`descriptor.py:25`, `:41`), `detach_goal_tasks` (`:968-994`), `_admit` wrapper label and admin read-only (`:91-114`), `create_task` order and reconcile `if goals` (`:448-484`), `get_task`/`list_tasks` filters and keyset paging (`:668-684`, `:736-773`), `validate_entity_references_for_write` (`:340-365`), schema validators (`schemas.py:18-81`, `:162-167`), `update_task` guards (`:599-629`), `_require_update_revision` (`:548-566`), `delete_task` raise sites (`:786-828`), `create_task_in_uow` idempotency guards and `task_id_conflict` (`:409-426`), `export_page` raises (`:154-157`), `validate_export_fences` raise sites (`:224-225`).

Fixed vs slice7: tasks:40 (`export_page` "checks fences through" `validate_export_fences`) is gone; the bullet `:41` now names both functions as module work. tasks:43 (`create_task_in_uow` reconciles) is gone; `:132` describes `create_task` → `create_task_in_uow` → goals reconcile correctly. tasks:144 (`ZoneInfoNotFoundError` escapes) is now "rejects a filter whose `timezone` cannot be resolved" (`:171`). tasks:162 ("`validate_export_fences` does not raise") is now "raises when the owner or record kind is wrong, or when more than 100 fences are supplied" (`:204`). None of these four came from a check firing (no verb, raise or exclusive removal on this page hit them); the writer produced different text.

Broken text: `:160` orphan Sources line (`schemas.py:30-31`) with no sentence: it belonged to the removed trigger unit #23. `:165` dangling "the same". `:62` second Sources line directly after `:60` (whole-file `public.py:1-1125`, no text between). `:135` Sources line separated from `:133` by an empty line, duplicating the table's locations.

### component--modules-goals.md (n 111: C 107 / W 1 / V 3)

No unit removed on this page (`removed_pages` has no goals entry).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :126 | "`_get` also delegates to `public.get_goal`, but only tests use it." | `_get` is the handler registered for the `goals.get` agent tool (`modules/goals/tools.py:205-214`, `add("goals.get", …, _get, …)`); the bullet `:40` on the same page lists `goals.get`. Slice7 W goals:101, unchanged in substance. The Y8 fix 6c (registrations count as callers) did not reach this sentence. |

V: `:21` "acceptance of AI-proposed plans" and bullet `:38` "Accepts AI-proposed plans" (no source says AI; the only origin comment found is "Optional owner-prepared proposal input", `apps/web/src/modules/dashboard/gadgets/goals-gadget.tsx:20`); `:96` "The table below lists…".

Checked and correct (examples): six routes and table, `lock_owned_goal_links` (`public.py:424-450`), `GoalRead.references_fit_goal_bound` (`schemas.py:131-135`), `_admit` wrapper `goal workspace` (`public.py:88-111`), `Goal` columns and defaults (`models.py:96-106`), all field constraints and model validators (`schemas.py:33-115`, `:177-265`), `create_goal` guards (`public.py:548-551`), plan-acceptance guards incl. 1000 manifests, `task_index`, repeated milestone IDs, `content_hash`, 100 entity locks (`:867-872`, `:905-938`, `:1016-1033`, `:1072-1074`), export guards and count-mismatch result (`:173-174`, `:239-250`), `ensure_demo_goals` (`seed.py:104-158`), `_admit_seed` (`seed.py:18-32`), 9-row data-effects table.

Fixed vs slice7: goals:85 ("The `GoalService` facade … performs all goal reads and writes") is not in this run's text (not in `pre_check_pages`). The V "depends on the core and auth layers" is gone.

Broken text: Sources lines are emitted one per cite after tables and short paragraphs: `:27/:29/:31` (three whole-file lines for the three intro paragraphs, all bunched after the third), `:110-124` (eight lines after one table), `:128-140` (seven lines after one 3-sentence paragraph; the first, `public.py:734-736`, is `get_goal`, not tools), `:144-148`. `:150` has no Sources line. No meta survivor, no dangling pronoun.

### key_flows.md (n 121: C 107 / W 6 / V 8)

Removals: 2 meta units, 2 sources fragments, 1 count rewrite (see Task 3). No Mermaid diagram on this page in this run (slice7 had two).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :49 | "Account deletion starts with 29 endpoints." | Created by the Y8 count rule (#36, "three endpoints → 29 endpoints"). The same sentence names the three deletion routes, and `core/auth/deletion_routes.py` declares exactly three (`:58`, `:84`, `:136`). 29 is the whole-repo slice total; the rule replaced a scoped count with a global one. |
| :69 | "`_get` calls `get_goal` and is used only by tests." | `_get` is registered as the `goals.get` tool handler (`modules/goals/tools.py:205-214`). Slice7 W goals:101, now also on this page. |
| :87 | "This guard [`_require_recent_reauthentication`] protects Google account linking and password-confirmed account deletion." | Its callers are `google_start` (`routes.py:739`), `_google_link_branch` (`:972`) and `google_unlink` (`:1142`); `accept_account_deletion` checks the password itself with `verify_password` (`deletion_routes.py:104-110`) and never calls the guard. |
| :121 | "Goal progress is derived, not stored as an input." | `manual_progress` lets the owner set `progress` directly (`modules/goals/public.py:519`, `goal.progress if goal.manual_progress else _calculate_progress(...)`; `GoalCreate.progress` `schemas.py:37`). Slice7 W key_flows:194 ("calculated, not entered by hand"), reworded. |
| :136 | "Session and CSRF checks do not change stored state." | `_account_session`, which every protected dependency calls, writes `row.last_seen_at = now` and commits (`core/auth/dependencies.py:131-133`); the page says so itself at `:72`. |
| :136 | "Session state is therefore changed only by the login and session paths, not by ordinary authenticated requests." | Same evidence: an ordinary authenticated request past the touch interval updates `last_seen_at` (`dependencies.py:131-133`). |

V: `:26` "accept AI-proposed plans" (unverified, see goals page); `:29` three meta sentences ("The page is organized around five questions…", "Read each flow as a sequence…", "The page does not describe the function of the `apps/web` component…"); `:37` "The AI plan acceptance flow starts in the web review screen" (AI unverified); `:69` "The approval lifecycle for write tools is described in the page overview, not in these lines." (meta); `:72` "The `auth_session` route updates `csrf_hash`" (only when the CSRF cookie is not current, `routes.py:1166-1181`) and "Account admission is checked with `lock_account_admission` before a session is granted" (its callers are `core/workspaces/access.py:273`, `core/workspaces/public.py:112`, `modules/settings/_settings/common.py:231`; not the login path; scored V as in slice7).

Checked and correct (examples): entry-point route lists, `ConfirmAcceptDialog` confirm gate `confirmationReady(...)` (`proposal-review.tsx:205`), worker sweep limit 4 and one stage per run (`deletion_worker.py:166-202`), goal detail/write mutations (`goal-detail.tsx:273-289`, `:326-360`), `accept_plan` replaces milestones (`goals/public.py:1089`) and passes an `idempotency_key` (`:978`) so the existence check in `create_task_in_uow` does run on this path (`tasks/public.py:409-426`), task tool → service mapping (`tasks/tools.py:45-125`), `_account_session` 401 cases, `get_active_account` rules, `_csrf_signature` 503 text, `_require_recent_reauthentication` 5-minute rule (`routes.py:425-430`), `_lock_auth_session` nowait/401 and `55P03` → 409 (`:432-493`), `authorize_account_erasure` `PermissionError` (`deletion_service.py:15-39`), receipt expiry and `deletion_status` projection (`:42-56`), `_call` table, `update_task` `GoalConflict` → rollback → `TaskConflict` (`tasks/public.py:652-654`), `_calculate_progress`, `_lock_goal` "first domain lock" docstring (`goals/public.py:383-402`).

Fixed vs slice7: key_flows:103 (existence check stated for the plain create path) is now stated for the plan-acceptance path, where it holds. key_flows:202 (`create_task_in_uow` reconciles) is now "Task create and update reconcile the parent goal" (`:127`, true of `create_task`/`update_task`). The "On each request, `auth_session` …" sentence (slice7 key_flows:111) is not in this run's text; its residue "The `auth_session` route updates `csrf_hash`" (`:72`) lacks the condition (V). The whole-file citations for model labels (`[C1]`, `[Entry Points]`) are gone; whole-file cites remain only for the intro (`:27`, `:30`) and `:128`, `:137`.

Broken text: none beyond the meta sentences at `:29`. The page's Error Handling paragraphs put "Sources:" inline at the end of the paragraph (`:83-115`), not on their own line, unlike every other page.

### overview.md (n 92: C 79 / W 2 / V 11)

Removals: 4 meta units (one of them a clause, #5) and 1 sources fragment (see Task 3). Tail cut flagged; the saved tail (Task 3) is a Sources line, and the page ends on a complete sentence (`:150`).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :81 | "…goal and task routes delegate to the goals module's service facade." | Task routes delegate to the tasks facade: `modules/tasks/routes.py:17` `from modules.tasks import public`, handlers call `public.list_tasks` etc. Only goal routes use `modules/goals/public.py`. |
| :101 | "Goal create and update are handled by the `GoalService` facade in `modules/goals/public.py` …" | `GoalService` (`modules/goals/public.py:1126`) has no caller outside its file (`git grep`, tests excluded); the routes call the module functions `public.create_goal` / `public.update_goal` (`modules/goals/routes.py:97`, `:134`). Slice7 W goals:85, moved to this page. The Y8 caller-less facade rule (6b) did not fire (a same-file `__init__` counts as a caller, per the Y8 report). |

V: `:24` "accept AI-proposed plans" (unverified); `:27` "This page summarizes…" (meta), "Flow-level detail is in [Architecture](architecture)." (navigation) and "That section reports only the configuration constants found in the code." (broken: meta removal #2 took "The provided context does not include build or run commands, so", leaving "That section" pointing at Architecture); `:56` "The configuration values below are the constants found in the code." (table intro); `:81` navigation sentence; `:127` "It also does not describe the `apps/web` component beyond its role as a user-interface component." (dangling "It" and still meta: removal #4 took the first sentence, #5 took the clause, the middle survived); `:141` "This is the module's public surface for goal reads" (said of a private helper `_current_entity_projection`); `:147` "…when an AI-proposed plan is accepted" (AI unverified); `:150` navigation sentence.

Checked and correct (examples): layout bullets and 8-edge layout diagram (web edges now use `src/modules/...`), 12-row constant table, descriptor values, the 11-row auth flow table and the 10-row goal/task table (now complete: Update and Delete rows present; the slice7 gap is closed), `_call` for goals (`goals/routes.py:38-59`), `session_middleware_secret` HKDF (`dependencies.py:25-44`), `account_deletion_status` `no-store` and 404 `deletion_receipt_unavailable` (`deletion_routes.py:143-147`), `ProposalReviewHeader` (`proposal-review.tsx:225-242`), `_to_task_read` (`tasks/public.py:279-281`).

Broken text: `:27` and `:127` (above). The goal/task table `:103-114` has no Sources line: the cut tail was exactly that line (Task 3).

### configuration.md (n 32: C 25 / W 0 / V 7)

Removals: 7 meta units (see Task 3).

V: `:28` "It also covers build and deployment and the environments the configuration is set up for." (dangling "It": meta removal #37 took "This page covers the configuration values…"; the dangling-pronoun rule did not fire, the survivor is itself meta), the platform sentence carrying raw `[C1][C2][C3]` labels (not mapped to citations, not stripped), and "Related reading: [Key Flows]" (navigation); `:34` table intro; table row `:55` `multi_workspace_enabled` "Read from settings; the default is not in the context" (meta inside a table cell; the default is `False` in `core/auth/public.py:60` signatures, the settings default is outside the slice); `:79` "The first is `public_origin` …" and "The second is `secure_cookies` …" (both dangling: removals #42 and #43 took "The context does not define per-environment configuration sets…" and "It shows two settings that depend on the deployment…", so "The first"/"The second" have no antecedent; the facts themselves are right, `dependencies.py:49-51`, `deletion_routes.py:42-55`).

Checked and correct: all 17 other table rows (`dependencies.py:18,20`, `routes.py:67,176-178`, `deletion_routes.py:31,33`, `goals/public.py:114-115`, `goals/erasure.py:12,14`, both descriptors, `tasks/erasure.py:12`), `_valid_csrf` window (`dependencies.py:72-74`), receipt cookie HTTP-only 7 days (`deletion_routes.py:33`, `:42-55`), descriptor registration and module-level instance, `session_idle_hours` optional (`dependencies.py:123-125`).

Fixed vs slice7: configuration:75 W ("It has no build scripts, container definitions, CI configuration …") is gone; this run's build/deployment meta pair (#40, #41) was removed and the next sentence starts with "Each module declares…", so no pronoun was left. The `[context:none]` Sources line is gone. The speculative "settings that most likely vary by environment" sentence is gone. "## Build and Deployment" keeps real content (`:73`), so the Y8b fixed line was not needed.

Broken text: `:28` (dangling "It", raw `[C1][C2][C3]`), `:79` ("The first", "The second"). The `[C1][C2][C3]` cite survived because removal #1/#32 strip only a whole `[C1][C2]` cite fragment on a Sources line; this one is inline.

### component--apps-web-modules-account.md (n 67: C 60 / W 1 / V 6)

Removals: 1 meta unit (#24, "The context lists them as consumed contracts…").

W:
| Line | Statement | Source evidence |
|---|---|---|
| :57 | "This component calls four backend HTTP endpoints." | The module calls ten: the four in the table plus `GET …/deletion-preview` (`account-deletion.tsx:146`), `GET …/deletion-status` (`deletion-api.ts:18`), `GET …/google/status` (`google-link.tsx:110`), `POST …/reauthenticate` (`:113`, `:128`), `POST …/google/start` (`:118`), `POST …/google/unlink` (`:133`). Slice7 W account:58, unchanged; the Y8 count rule recomputes from the understanding's consumer pairs, which hold the same four. |

V: `:27` "`deletion-api.ts`, which is how this feature reaches the backend" (one of several paths; `google-link.tsx`, `change-password-dialog.tsx`, `preferences-dialog.tsx`, `account-deletion.tsx` call `apiRequest` directly); `:30` navigation sentence; `:68` "uses `AccountDeletionIntro` to call `GET /api/v1/exports/json`" (a download link, `account-deletion.tsx:52`, not a call); `:90` "The text does not describe where `password`, `providerError`, or `error` are stored or how they are cleared." (meta survivor: "The text does not describe" is not a pattern); `:94` "`discardAndReload` exits with a plain `return`" and "`retryLoad` … also returns without an error under the `!latest` condition" (both branches call `setReloadError(true)` before `return`, `preferences-dialog.tsx:641-644`, `:664-667`; the Y8 guard-exit hint "returns without an error" is true about throwing but hides the error flag the user sees).

Checked and correct (examples): bullets (12-char rule and CSRF replacement `change-password-dialog.tsx:24-75`, Google redirect `google-link.tsx:124`, `DELETE` + password gate `account-deletion.tsx:158`, export link `:52`, user menu items `user-menu.tsx:121-131`), `deletion-api.ts` fallback, `skin-picker.css`, `index.ts` seven re-exports, `GoogleLinkControls` render logic (`google-link.tsx:53-97`), `readAccountDeletionStatus` throw, status alert/404/retry (`deletion-status.tsx:66-85`), `maxLength` 128 and 80, `password.mismatch`.

Fixed vs slice7: account:93 and :97 (`!latest` read as "stale state" / "no longer current") are gone; the guard is now described by its exit kind, which is true about raising but drops the `setReloadError(true)` effect (V, see above). The two "The snippet does not show…" survivors are gone (not in the pre-check text). The V "the intro view, which calls `AccountDeletionIntro`" is now "uses `AccountDeletionIntro` to call" (still V).

Broken text: `:82/:84/:86` three identical Sources lines in a row for one paragraph; `:96/:98`, `:110/:112`, `:116/:118/:120` one Sources line per cite. `:59` Sources line sits between the one-sentence count claim and its table.

### component--apps-web-modules-goals.md (n 72: C 62 / W 0 / V 10)

Removals: 2 meta units, 1 sources fragment (see Task 3). Issues: `retried_repetition` ×2; two near-duplicates remain (below).

V: `:23` "This page covers the web goals feature at `apps/web/modules/goals`." (meta; path lacks `src/`) and "…accept AI-proposed goal plans" (unverified); `:34` bullet "Lists goals … can also show an explicit list of goal IDs" (near-duplicate of `:29`); `:38` "single goals through `fetchGoalsByIds`" (`fetchGoalsByIds` is the batch lookup that reuses `getGoal`, `api.ts:22-41`; single goals come from `getGoal`, `:17-18`); `:56` "Reviews AI-proposed goal plans" (unverified); `:68` index barrel paragraph (near-duplicate of `:26`); `:93` "The table below lists…"; table rows `:103-104` Caller "(none recorded)" (generator vocabulary; the callers are the `GoalForm` save mutation, `goal-form.tsx:277`, `:287`); `:131` "AI-proposed plans are checked before acceptance" (unverified).

Checked and correct (examples): barrel re-exports (`index.ts:1-6`), `public-api.ts` type re-exports, `GoalList` filters/ID mode, detail controller and admin-hidden Edit/Delete (`goal-detail.tsx:406-466`), `deleteGoal` sends revision (`:289`), `csrfHeaders` on all four writes (`api.ts:48,60,72,83`), `asciiProgressBar`, `goal-skin.css` (`:1-8`), six endpoints, six data-effect rows with callers, `CurrentGoalReview` adopts revision (docstring `goal-current-review.tsx:7`, `onAccept` at `goal-detail.tsx:462`, `goal-form.tsx:127`), title/progress/milestone guards (`goal-form.tsx:55-87`, `:171`, `:220-222`, `:392`), `proposalDeadlinesAreValid`, `AcceptError`, `GoalReadStatus`, three `refreshCurrentGoal` variants.

Fixed vs slice7: the slice7 V "the page does not write against a revision it has not seen" is replaced by the docstring-backed "adopts the goal's revision for the next write" (C).

Broken text: every Responsibilities bullet carries an inline "Source: […]" and then a separate "Sources:" line with the same cite (`:34-64`); the Sources line `:54` (`api.ts:43-87`) belongs to the CSRF bullet `:60`, which has none of its own. `:108` and `:110` two Sources lines for one paragraph.

### component--apps-web-modules-tasks.md (n 56: C 52 / W 1 / V 3)

Removals: 4 meta units (see Task 3); #29 left the pronoun at `:77` without its subject.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :91 | "It returns an error when the form cannot be saved (`!canSave`), a mutation is already pending, the title is blank, or a due instant is supplied without a timezone designator." | `task-form.tsx:286` is a bare `return;`. It raises no error and sets no error state; the submit is skipped silently. This is still wrong from slice7 web-tasks:102. The Y8 guard-exit hint did not change the wording. |

V: `:77` "It types each task…" (dangling: its subject sentence was removed as meta #29); `:80` "relates each task to an owner, to goals, and to workspaces through association relations" (`modules/tasks/models.py` has foreign keys only, `:36-71`; no `relationship()`); `:95` "`handleSubmit` also enforces the title as required…" (near-duplicate of `:91`).

Checked and correct (examples): `index.ts` re-exports and `public-api.ts`; `TaskViewSelect`/`TaskListNotices`/`TaskRows`/`matchesSelectedView`/`matchesKeywords` (`task-list.tsx:45,63,104,124,169`); `useTaskToggle` sends `expected_revision` and on 409 reloads with `getTask` into `setConflictedTask` (`task-list.tsx:345-373`); `fetchTasksByIds` dedups, caps at 100, maps 404 to `missing` (`api.ts:38-56`); `fetchTasks` builds the query from `TASK_FILTER_KEYS` (`api.ts:21-30`); the five endpoint rows; field limits 500/10000 and the dueAt alert pattern (`task-form.tsx:54,58,108`); form `refreshCurrentTask` clears the current task first (`:269-281`); `TaskReadStatus`, `TaskDeleteError` with `task.deleteConflict` and `onUseRevision` (`task-detail.tsx:115-206`); detail `refreshCurrentTask` (`:311-322`); `dueLabel` (`due-label.ts:14-38`); backend model defaults `uuid7`, `'inbox'`, `1`, `now()` and the extra `workspace_id`/`deleted_at` fields (`models.py:58-80`).

Fixed vs slice7: none of slice7's W items on this page are fixed (the only one, web-tasks:102, is now `:91`).

Broken text: `:77` dangling "It". The Sources lines `:93`, `:97` and `:111` cite `task-form.tsx:287` (`mutation.mutate()`); the guard is on `:286` (off by one). `:105-107` are three stacked Sources lines for one list.

### Index pages (5 pages, n 10: C 7 / W 0 / V 3)

These are one-line link summaries. V: `index--components.md` goals line "accepting AI-proposed plans", `index--flows.md` "AI plan acceptance", `index--overview.md` "AI-proposed plan acceptance". All three are unverifiable by the same rule as the content pages (`goals-gadget.tsx:20`: "owner-prepared proposal"). The rest match their pages and the source.

## Totals

| Run | n | C | W | V |
|---|---|---|---|---|
| slice7 | 938 | 91.8 % | 2.2 % (21) | 6.0 % |
| **slice8** | **986** | **889 (90.2 %)** | **16 (1.6 %)** | **81 (8.2 %)** |

Per page (n / C / W / V): architecture 152/140/2/10; core-auth 147/136/2/9; modules-tasks 126/114/1/11; modules-goals 111/107/1/3; key_flows 121/107/6/8; overview 92/79/2/11; configuration 32/25/0/7; web account 67/60/1/6; web goals 72/62/0/10; web tasks 56/52/1/3; index pages 10/7/0/3.

Reading: W fell from 21 to 16 (2.2 % to 1.6 %). Of the 16, 8 are slice7 errors that remain and 8 are new. Two of the new ones were created by the count rewrite (core-auth `:135`, key_flows `:49`). C fell 1.6 points because V rose: there are 15 dangling or broken units left by whole-sentence removals, near-duplicates are still present, and the AI-proposed wording repeats on more pages.

## Task 2: status of the 21 W items from slice7

| slice7 item | Status in slice8 | Where now / note |
|---|---|---|
| architecture:75 | fixed | absent |
| core-auth:34 | fixed | absent |
| core-auth:55 | fixed | absent |
| core-auth:135 | fixed | absent |
| core-auth:197 (`_google_link_branch` returns None on lock failure) | still wrong | core-auth `:235`, narrowed but a busy lock still raises 409 (`routes.py:432-440`, `:466-468`, `:475-493`) |
| modules-tasks:40 | fixed | different writer text, no check fired |
| modules-tasks:43 | fixed | same |
| modules-tasks:144 | fixed | same |
| modules-tasks:162 | fixed | same |
| modules-tasks:153 (`_task_goal_locator` raises on missing goal) | still wrong | modules-tasks `:180` (`public.py:537-545` raises `TaskMissing` for a missing task) |
| modules-goals:85 (`GoalService` handles create/update) | still wrong | moved to overview `:101` (no caller; routes call `public.create_goal`/`update_goal`, `goals/routes.py:97`, `:134`) |
| modules-goals:101 (`_get` used only by tests) | still wrong | modules-goals `:126` and key_flows `:69` (`goals/tools.py:205-214` registers it as `goals.get`) |
| key_flows:103 | fixed | absent |
| key_flows:111 | vague | the `auth_session` `csrf_hash` sentence now states no condition |
| key_flows:194 (progress derived, not stored) | still wrong | key_flows `:121` (`manual_progress`, `goals/public.py:519`, `schemas.py:37`) |
| key_flows:202 | fixed | absent |
| configuration:75 | removed rightly | its meta pair (#42-43) was removed; it left "The first / The second" dangling at `:79` (V) |
| account:58 (endpoint count) | still wrong | account `:57` "four" (the real count is 10) |
| account:93 | vague | `:94` "plain return" leaves out the `setReloadError(true)` before it (`preferences-dialog.tsx:641-644`) |
| account:97 | vague | same, `:664-667` |
| web-tasks:102 (guard "returns an error") | still wrong | web tasks `:91` (`task-form.tsx:286` bare `return;`) |

Counts: fixed 10, still wrong 7, removed rightly 1, vague 3 (total 21).

## Task 3: removal check (43 `removed_units`)

Check mix: meta 27, sources 4, duplicate 5, count 2 (rewrites), identifier 2, label 1, raise 1, trigger 1. That makes 41 removals and 2 rewrites.

| # | Page | Check | Verdict |
|---|---|---|---|
| 1 | overview | sources | right (raw `[C1][C2]`) |
| 2-5 | overview | meta | right |
| 6-7 | architecture | meta | right |
| 8-12 | architecture | duplicate | right; the first copy was dropped and the later one kept, so no loss (`:36` now reads before its antecedent) |
| 13 | architecture | label | right to drop `table:http_endpoints`, but it broke `:89` |
| 14 | architecture | identifier | removed a whole sentence for one identifier; low-value content, left `:44` dangling |
| 15 | architecture | identifier | "Several `config.value` entries set session, CSRF, and receipt behavior": true but vague; minor loss |
| 16-17 | core-auth | meta | right |
| 18 | core-auth | meta | right, but left `:131` "None are listed here." dangling |
| 19 | core-auth | count | **false rewrite**: "four tables" became "six tables"; the true count is 4 (`models.py:27,68,92`, `deletion_models.py:17`). This created a W |
| 20-21 | modules-tasks | meta | right |
| 22 | modules-tasks | raise | **false removal**: `validate_entity_references_for_write` does raise (`tasks/public.py:340-365` catches `LookupError` and raises `ValueError`); the fact partly survives at modules-tasks `:146` and key_flows `:107` |
| 23 | modules-tasks | trigger | **false removal**: `TaskCreate.due_at_must_be_aware` raises `ValueError` for a naive `due_at` (`modules/tasks/schemas.py:26-32`); left the orphan Sources at `:160` and the dangling "the same" at `:165` |
| 24 | account | meta | right |
| 25 | web goals | sources | right |
| 26-27 | web goals | meta | right |
| 28, 30, 31 | web tasks | meta | right |
| 29 | web tasks | meta | right, but left `:77` "It types…" dangling |
| 32-33 | key_flows | sources | right (raw label / cut link) |
| 34-35 | key_flows | meta | right |
| 36 | key_flows | count | **false rewrite**: "three endpoints" became "29 endpoints" at `:49`; the sentence's scope is the three listed endpoints. This created a W |
| 37 | configuration | meta | right, but left `:28` "It also covers…" dangling |
| 38-41 | configuration | meta | right |
| 42-43 | configuration | meta | right, but left "The first… / The second…" dangling at `:79` |

Result: **2 false removals out of 41** (#22 raise, #23 trigger) and **2 false count rewrites out of 2** (#19, #36). slice7 had 0 false removals out of 19.

True content lost:
- **The `TaskCreate.due_at_must_be_aware` rule** (a naive `due_at` is rejected with `ValueError`) is now on no backend page.
- The raise behaviour of `validate_entity_references_for_write` survives elsewhere (modules-tasks `:146`, key_flows `:107`), so the loss is partial.
- The `config.value` sentence (#15) was vague, so little was lost.

`truncated_tails` has 1 entry (overview): the cut Sources line of the goal/task route table. All the table rows are present, so only citations were lost.

## Task 4: broken text

No H2 section was left with only the fixed line "Not covered by the indexed sources." (that line appears on no page).

| Kind | Where |
|---|---|
| Dangling pronoun or reference after a removal | architecture `:36` (antecedent moved 40 lines later), `:44`; core-auth `:131`; modules-tasks `:165` ("the same"); overview `:27` ("That section…"), `:127` ("It also does not describe…"); configuration `:28` ("It"), `:79` ("The first" / "The second"); web tasks `:77` ("It") |
| Sentence broken by a label removal | architecture `:89` ("The generated lists each route…"; also false, since the table is on the page) |
| Orphan Sources line (its sentence was removed) | modules-tasks `:160` |
| Misaligned Sources line | architecture `:48`, `:50` (cites sit in `:46`); web goals `:54` (belongs to the CSRF bullet `:60`); web tasks `:93`, `:97`, `:111` (cite `:287`; the guard is on `:286`) |
| Stacked or doubled Sources lines | web goals `:34-64` (inline "Source:" plus a "Sources:" line with the same cite), `:108`/`:110`; web tasks `:105-107` |
| Meta survivors | architecture `:28`, `:89`, `:159`; web goals `:23`, `:93`; account `:90` ("The text does not describe…"); configuration table intro |
| Raw internal labels in prose | configuration `:28` (`[C1][C2][C3]`) |
| Generator vocabulary | web goals table rows `:103-104` "(none recorded)" |
| Cut tail | overview: last Sources line (see Task 3) |

## Task 5: remaining W items by cause

| Cause | W items | Code rule |
|---|---|---|
| Count rewrite with the wrong scope (the Y8 count check) | core-auth `:135` "six tables", key_flows `:49` "29 endpoints" | Rewrite a count only when the noun's scope in the sentence matches the scope of the recomputed set (same module, same file set), and never change a count that equals the number of items listed in the same sentence. Without a scope match, drop the rewrite and keep the original. |
| Test-only hint on a registered handler | modules-goals `:126`, key_flows `:69` (`_get` "only tests") | A symbol that appears as a value in a registration (tool table, route decorator, `handler=`) is not test-only. Feed registrations into the caller set before the "used only by tests" check, and remove the sentence if it disagrees. |
| Caller-less facade presented as the path | overview `:101` (`GoalService`), overview `:81` (task routes "through the goals facade") | For "X handles / delegates to Y" check that the route file imports or calls Y (import graph). If no import exists, drop the sentence. This rule exists for symbols but did not cover the module-level wording or the moved sentence. |
| Guard read as an error or a lock-failure return | core-auth `:235`, modules-tasks `:180`, web tasks `:91` | For a guard-exit sentence, read the exit statement: a bare `return`/`return None` means "skips", `raise X` means "raises X". Reject "returns an error" when the exit is a bare return, and check the condition's subject against the branch the cite points at. The `:91` case has the cite and the guard on the same line, so it is checkable. |
| Exclusivity in new wording | architecture `:152` ("private to … only through") | Extend the exclusive pattern to "private to", "only through", "only via", and check imports of the named model across the whole repo, not just the slice. Partly **no sound rule** when the counter-evidence is outside the indexed slice. |
| Caller attribution ("X protects Y") | key_flows `:87` (`_require_recent_reauthentication` "protects account deletion") | Check "X protects/guards Y" against the call graph: Y's handler must call X. A cheap check, since callers are already indexed. |
| Over-general summary | key_flows `:121` ("progress is derived, not stored"), `:136` ×2 ("checks do not change stored state") | **No sound rule.** A negative over a whole subsystem needs a search for writes across files. A partial check: flag "not stored" / "does not change" when a column or an assignment with the same name exists in the cited files. |
| Wrong UI link meaning | architecture `:78` (export link read as the deletion preview) | **No sound rule** (it is semantic). A weak check: an `href` with `download` is not a "read/preview". |
| Undercount from partial facts | account `:57` "four endpoints" (the real count is 10) | Recompute an endpoint count from the page's own endpoint table or the cited client file. This is the same check as the count rule, but it only fires when the scope matches (see the first row). |

False removals (#22 raise, #23 trigger): both checks removed true sentences. Rule: the raise and trigger checks must look inside the cited function body for `raise`, including `except … raise` and validator decorators, before removing. If the cited body cannot be read, keep the sentence rather than removing it.
