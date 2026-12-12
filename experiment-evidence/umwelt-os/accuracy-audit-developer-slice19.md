# Accuracy audit, developer pages slice19 (design wiki, live run after wave Z5)

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c` (HEAD checked: `31d120c`). The test repository is a web application.
Pages: `slice19-design_pages/` (15 pages). Pre-check text: `pre_check_pages` of `slice19-design_run_report.json`, dumped to scratch and diffed against the final pages. Baseline: `accuracy-audit-developer-slice18.md` and `slice18-design_pages/`.
Method: targeted, as the brief says. Every statement on every page is scored with the slice18 C/W/V rules (unit = one sentence, table row or Mermaid edge; headings, code blocks, file lists and Sources lines are not units; C correct, W contradicted by source, V vague/unverifiable/meta/navigation/intro/near-duplicate/broken/"AI-proposed"; advice naming a true location is C). Slice18 evidence is reused where a claim reappears; source reading is spent on new or changed claims. Counts by hand, about ±5 %.
Audit date: 2026-12-12. Read only. No `.env` read. No page, repo or code changed. This file is the only output; written page by page.

Run facts (controller): 187 s, 15 pages. Citations 776 final (file 100 %, range 100 %, with range 86.3 %, names 92.2 %, 5 problems). `removed_units` 96: meta 30, sources-merge 18, tidy 16, `sources` 8, exclusive 5, duplicate 5, label 4, dangling 4, guard 2, identifier 1, file_attribution 1, count 1, caller 1. `rewritten_units` 2 (overview `AcceptPlanButton.onClick` -> `onClick`; overview a stray `[modules/goals/public.py:355-380]()` cite dropped). `truncated_tails` 4. Issues: `tail_cut` overview, core-auth, modules-tasks, key_flows; `retried_repetition` modules-goals.

Removed-unit numbers below (#1-#96) are the order of `removed_units`. Line numbers are final-page lines in `slice19-design_pages/<page>.md`.

## Task 1: page-by-page scoring

### overview.md (n 81: C 69 / W 2 / V 10)

Removals: 3 label (#1-#3, the raw `[C1]() [C2]()` cite labels at the end of the three Purpose paragraphs; right to strip), then 3 **tidy** (#23-#25): each Purpose paragraph, left ending in a bare "Sources:" by the label strip, was removed whole. #23 ("The source material for this run includes only some folders …") is run meta, right. **#24 and #25 are false**: "The repository holds an owner-scoped personal workspace for goals and tasks. It includes a web UI, REST APIs, agent tools, and a secured authentication and account layer that supports account deletion." and "Owners can create, view, edit, and delete goals and tasks. Visitors can sign in with a password or Google, and signed-in users can manage their sessions. Account deletion uses resumable erasure tracking." (5 true sentences; the routes, `google_callback`, session routes and `ErasureProgress` all exist). The section `## Purpose and Scope` (`:22`) is now **empty**. 5 meta (#4, #5 clause, #6, #7, #8: page/context meta; right). 1 identifier (#9 "The `goals` descriptor has `enabled=True` and `erasure_order=60`. The `tasks` descriptor has `id=tasks` and `version=1.0.0`."; **false**: all four values are right, `modules/goals/descriptor.py:16`, `:39`, `modules/tasks/descriptor.py:12-14` (`id="tasks"`, `version="1.0.0"`); the check fired on `id=tasks`, which is not a literal source string because of the missing quotes). 1 exclusive (#10 "Pair this with … the [Architecture] page, which explains … how session persistence stays private to `core/auth`."; right, item A family plus navigation). 12 tidy (#11-#22, list-form cites `- [file:range]()`; not in `pre_check_pages`; the Repository Layout section now has a Sources line (`:35`), so slice18's uncited Repository Layout (#5 there) is fixed). Rewrites: `AcceptPlanButton.onClick` -> `onClick` (the sentence stays W, see below); a stray goals cite dropped from the last Sources line after #10 (right). Tail cut: a trailing Sources line (the cut text is the first cite of the Repository Layout line, which is whole on the page; harmless).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :59 | "The deletion worker stores only SHA-256 digests of opaque authentication tokens, not the tokens themselves." | New, low impact, misattribution. `_hash` ("Return the SHA-256 digest used to persist opaque authentication tokens") is in `core/auth/dependencies.py:44-46`; the receipt digest is stored by `accept_account_deletion` (`receipt_hash=_hash(token)`, `core/auth/deletion_routes.py:118`). `deletion_worker.py` never calls `_hash` and stores no token (grep). Slice18 wrote the same fact with the right subject ("Session and CSRF tokens are persisted only as SHA-256 digests"). |
| :125 | "`onClick` in `ProposalReview` accepts a plan, and `ConfirmAcceptDialog.onConfirm` asks for confirmation first." | New, model paraphrase, roles inverted. The `AcceptPlanButton` `onClick` only opens the dialog (`setConfirmation(...)`, `setConfirm(true)`, `apps/web/src/modules/goals/proposal-review.tsx:413-416`); the accept runs in `onConfirm={(value) => accept.mutate(value)}` (`:432`), called from the dialog's confirm button (`:206-213`). The rewrite (`AcceptPlanButton.onClick` -> `onClick`) did not change the claim. |

V: `:26` two table-intro/scope sentences; `:39` "They are not read from environment variables in the excerpts provided." (context meta); `:65` four intro sentences ("grouped by flow", "Each group lists the method, path, and handler" (only goals and tasks have tables), "The flow pages linked from this section are not listed in the available context …" (context meta; the meta check misses "not listed in the available context")); `:100` "AI plan proposals are accepted with `accept_plan`." (AI unverified); `:131` "Protected routes and write requests use CSRF token signing, validation, and origin checks." (read routes under `require_account` check no CSRF; loose); `:139` "… linked Google identities are stored as Google Sign-In Links." (the model is `GoogleIdentity`, `core/auth/models.py:85`; "Google Sign-In Links" is in no source file; its cite `dependencies.py:1-218` does not fit).

Checked and correct (examples): 4 layout rows (`tests/unit/modules/goals`, `tasks` exist); config bullets (`SESSION_COOKIE`, `CSRF_MAX_AGE_SECONDS` and the expired/too-far-future rule `dependencies.py:63-77`, `OWNER_LOCK_WAIT_SECONDS`, the three login-throttle constants `routes.py:176-178`, `RECEIPT_COOKIE`, `RECEIPT_SECONDS`, `ERASURE_TABLES` `("goals",)` `goals/erasure.py:12`, the sweep "at startup/every thirty seconds" docstring `deletion_worker.py:167` and `CronSpec(recover_account_deletions, 30, run_at_startup=True)` `apps/worker/main.py:529`, `GOAL_EXPORT_PAGE_BYTES`, `MAX_REVISION`); all 22 route mentions in Main Flows and the two route tables (`/deletion-preview`, `/deletion`, `/deletion-status` under prefix `/api/v1/auth/account` `deletion_routes.py:30-136`; `/{goal_id}/accept-plan` `goals/routes.py:166`); 6 deletion-diagram edges; web UI sentences 1, 3-6 (`AccountDeletionDialog` with the retry button `account-deletion.tsx:61`, `:88-95`); Technology Stack sentences 1, 2, 4, 5; Where to Start 15 sentences (`receipt_token` `deletion_routes.py:36`, `set_receipt_cookie` `:42`; `_writer` `goals/tools.py:87`, `register_goal_tools` `:156`; `_call`; `_current_entity_projection`; `_to_task_read`; `csrf`).

vs slice18: the slice18 W (`ProposalReviewHeader` "entry point") is not written (Where to Start no longer names it). Two new W (the SHA-256 subject, the onClick/onConfirm inversion). The goal-flow stub and missing task group of slice18 are gone: both groups are whole, each with a route table. Main Flows Sources lines: each sits under its own paragraph in `pre_check_pages` already and on the final page (`:69`, `:73`, `:77`, `:81`, `:98`, `:111`, `:123`, `:127`), so the slice18 one-paragraph shift is not on this run and Z5 concern 3 (goal cites merged under the deletion paragraph) did not materialise. Purpose is lost (see #24/#25).

Broken text: `:22` **empty section** `## Purpose and Scope` (heading with no body, left by label strip + tidy). `:146`, `:149`, `:152`, `:155`, `:158`, `:161` Sources lines sit directly under their paragraph with no blank line (rendering joins them to the paragraph; same layout in `pre_check_pages`; cosmetic). Mixed separators: Technology Stack lines use "; " between cites, the rest spaces (harmless).

### architecture.md (n 147: C 134 / W 1 / V 12)

Removals: 1 `sources` (#26 a "· · · · ·" separator line; right), 7 meta (#27-#33: diagram pointers, "This page covers only the parts included in this run.", the "3 of 23 … 2 of 23 … 1 of 9" scope sentence (counts right, run meta), "it is not repeated here."; right), 1 duplicate (#34 "The web UI modules depend on the server only through HTTP.", twin `:71`; right), 1 label (#35 `` `table:http_endpoints` ``; right to strip, but see broken text), 2 exclusive (#36 "Web UI modules are kept separate from server modules, and session persistence is private to `core/auth`.", #37 "Session persistence is private to `core/auth`, and other code reaches it only through `revalidate_account_session`."; **right**, item A: `core.auth.models` is imported by 28 non-test files outside `core/auth` (grep at `31d120c`)). No tail cut.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :170 (table cell) | "Login Session \| `AuthSession` (session persistence private to core/auth)" | Item A (carry-over, tenth run), now only in a table cell: the exclusive check removed the three prose copies on this page (#36, #37) and one on core-auth (#38), but does not read table cells. `AuthSession`/`Owner` are imported from `core.auth.models` by 28 non-test files outside `core/auth`. One site. |

V: `:26` "Each feature is a module that exposes a public facade or entry point and registers descriptor metadata with core." (whole-repo generalisation, hedge-free but near-true for backend `modules/*`, 22 of 23 with `descriptor.py`; web modules register nothing; the Z5 generalisation check does not match it, no "web … backend" pair); `:34` "Other folders are outside the scope of this page." (page meta); `:40` diagram pointer; `:77` "… the deletion introduction reads `/api/v1/exports/json` before the user confirms" (a download link, slice8-18 V); `:88` both sentences (intro; the second is broken, see below); `:110` "… accepts an AI-proposed plan" (AI unverified); `:154` "Each feature module keeps its own persistence model private …" (generalisation; `modules.goals.models` is imported outside the module only by `infrastructure/postgres/migrations/env.py:64`, so near-true, unhedged); `:166` table intro; `:183` "Each module declares which of its tables take part in account erasure." (slice17 V wording back); `:193` table intro; `:213` "Task write tools are gated by configuration." (the gate is the per-tool permission; slice17-18 V).

Checked and correct (examples): `:30` `acceptPlan` path; Components (`delete_goal` lazy `from modules.tasks import public as tasks` + `detach_goal_tasks` `goals/public.py:821-824`; `create_task_in_uow` in plan acceptance `:965`; `reconcile_task_milestone` callback; `lock_account_lifecycle` `public.py:300`, `provision_bootstrap_account_in_uow` `:41`, `account_id_for_email` `:283`; five deletion files; worker imports and calls `erase_account_data` `deletion_worker.py:68`, `:100`); 4 generated diagram edges; Dependencies (11 client calls; `useChangePassword`, `usePreferencesSave` PUT; `_account_session` → `session.get(AuthSession, _hash(token))` → `get_active_account` "normalized email, a password hash, and its own default workspace with owner membership" `dependencies.py:109-146`, `public.py:57-70`; `request.app.state.settings`; `linked_task_completion`); Endpoints (4 group paragraphs, 18 + 6 + 5 route mentions, 29 table rows, all paths checked against the `@router` lines and prefixes); Data (Goal JSONB `milestones`, `entity_ids`, `accepted_proposals` and check/unique constraints `goals/models.py:40-104`; `Task` docstring 5 sentences; `AuthSession` `token_hash` primary key, `owner_id`, `expires_at` index, `Owner` account-state and email constraints `core/auth/models.py:29-72`; 5 entity rows; `authorize_account_erasure` `queued`/`running`/`failed`, account and workspace match, `account_state != "disabled"` → `PermissionError` `deletion_service.py:15-39`; the eight phases `deletion_cleanup.py:196-240`; `ErasureProgress`; `AccountErasureStageError`; sweep; tasks erasure tuple; goals `erasure_order`; `getGoal` in `ProposalReview` `proposal-review.tsx:358`); Cross-cutting (per-route account / account-write actions; deletion `require_account` / `require_account_write` `deletion_routes.py:62`, `:89`; 11 workspace-action rows; checkbox `disabled` `task-list.tsx:184`; edit form and delete dialog only when `!isAdminViewer` `task-detail.tsx:357`, `:405` (slice18 V, now unambiguous, C); `tasks.write` `tools.py:162`; `update_task` filter, `TaskMissing`, `require_active_goal_link`, `validate_entity_references_for_write` when `entity_ids` change, `multi_workspace_enabled` passed to each helper `public.py:569-625`; 7 config sentences).

vs slice18: W A drops from a prose sentence to a table cell (exclusive check: 3 removals on this page and core-auth, all right). The slice18 V "Goal reads are made by the goals service and by the web proposal review screen" is gone; `:200` admin-viewer wording is now C; Endpoints is whole and its group paragraphs each carry their own cites (`:96`, `:100`, `:106`, `:112`, `:118`): **the slice18 one-paragraph Sources shift is not on this run** (in `pre_check_pages` the lines already sit under their own paragraphs). The tail-cut tasks-erasure sentence of slice18 is replaced by the full Data section.

Broken text: `:88` "The full method, path, and handler table is already on the page as." — a **dangling fragment**: the label strip (#35) took `` `table:http_endpoints` `` and the meta check (#33) took ", so it is not repeated here", leaving "as." (pre-check: "… already on the page as `table:http_endpoints`, so it is not repeated here."). Z5 item 2 drops emptied parentheses only; this is the same defect in a new shape. `:28`, `:36` Purpose Sources lines (`core/auth/routes.py:634`) fit neither paragraph (misplaced cites, as slice18 `:28-30`). Cross-cutting carries its Sources inline at the end of each paragraph (`:189`-`:217`; readable).

### component--core-auth.md (n 129: C 122 / W 2 / V 5)

Removals: 1 exclusive (#38 "Session persistence is private to `core/auth`, and the public facade in `core/auth/public.py` is the only path other modules use to reach account and session data."; right, item A). 1 guard (#39 "`_google_link_branch` returns `None` when an ownership check fails, and it rolls back the session before doing so."; **right, borderline**: the docstring says the same with an exception, "or ``None`` (rolled back, except for a malformed owner id which has no open locks) when any ownership check fails" (`core/auth/routes.py:938-941`), and the malformed-id exit returns without rollback (`:942-944`); the sentence drops the exception). 1 dangling (#40 "Those checks cover a malformed `owner_id`, a Google subject already linked to another owner, a missing owner, a changed auth session hash, an inactive account, and a subject or identity mismatch."; **false, chained** (#41 shape): all six are real `return None` exits of `_google_link_branch` (`:942-944`, `:951-953`, `:955-957`, `:961-971`, `:975-979`); "Those checks" binds to the removed #39, and the Z5 `_own_follow_up` exemption covers only a repeated pronoun or "It/They also …", not a demonstrative "Those <noun>"; see Task 2). 8 sources-merge (#41-#48, the Error-Handling stacked lines joined with ", " under their own paragraph `:195`, `:201`, `:209`, `:212`; right). Tail cut 1: the last Data paragraph ("`process_account_deletion` loads the operation by id and commits its status updates, and `rec…") is gone, and `:181` is left without a Sources line.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :32 | "Feature modules such as goals and tasks, along with the web UI modules, sit outside this component and reach account and session data only through the public facade in `core/auth/public.py`." | Item A (carry-over), second site: the exclusive check removed the "Session persistence is private …" wording (#38) but not this one (no "private"). `modules/tasks/public.py:25` `from core.auth.models import Owner`; 28 non-test files outside `core/auth` import `core.auth.models`. |
| :99 | "The component exposes 17 HTTP endpoints under `/api/v1/auth`." | New, count. The table right below lists 18 handlers (15 in `routes.py`, 3 in `deletion_routes.py`, all under `/api/v1/auth`); slice18's core-auth table also had 18 rows. Rule-catchable (count vs the table's own rows); the Z4 count check fired on web account (#60) but not here. |

V: `:30` "This run covers only that slice, so the other `core/` folders are outside the scope of this page." (run meta); `:56` "`finalize_account_erasure` removes sessions, Google identities, and the owner record only after cleanup finishes" (account 1 is kept as a tombstone; `:93` on this page states the tombstone; slice18 V); `:61` table intro; `:85` "The caller W4 passes the result to `lock_access_fence(auth_sessions=(ref,))` …" ("W4" is a work-package label from the docstring, `public.py:186-188`, not a caller); `:132` intro.

Checked and correct (examples): Purpose sentences (`setup_status`, `create_owner`, `/api/v1/auth`); 7 bullets (`_login_keys` `routes.py:181`; Argon2 dummy check; `google_client`; `_google_userinfo_valid` `:1018`; `_account_session` idle timeout; `_lock_owner_session` CSRF recheck; `_require_recent_reauthentication`; receipt cookie; advisory lock; `authorize_account_erasure`); 9 key-file rows and 5 key-file paragraphs (`erase_auxiliary_data` "Only numeric SCAN progress and a checkpoint-completed marker" `deletion_auxiliary.py:54-64`; sweep docstring `deletion_worker.py:167-170`; `authenticated_session_ref` "carries no bearer and proves no later validity", 401 `public.py:183-204`; `_table_owner`; recovery tombstone); 18 endpoint rows; dependency bullets and 6 helper bullets; Data (4 entity rows incl. table names `owner`, `auth_session`, `google_identity`, `account_deletion_operations`; bootstrap provisioning; session-row changes; `_LAST_SEEN_TOUCH_SECONDS` = 300; password change; Google link writes incl. `email_verified_at` only when emails match and `session.delete(auth)` `routes.py:980-993`; `accept_account_deletion` writes); Error Handling (`_allow_attempt` `per_address > 5 or (action != "login" and global_count > 20)` → 429 `:167-173`; `_login_precheck` `remaining > 0` `:200-205`; `_csrf_signature` 503; `_valid_csrf` missing and expiry exits (no count claimed now); `_current_session`; `_account_session` 401s; the four `accept_account_deletion` raises `deletion_routes.py:98-116`; `process_account_deletion` checkpoint, id and PID raises `deletion_worker.py:85-117`; `normalize_account_email` 320 / one `@` / whitespace / local 64, "syntax normalization only" `public.py:22-38`; `_consume_google_state` 503 on `RedisError`/2 s timeout "so a lost state never looks like a replay" (now tied to the 503, as the docstring says: slice18 V fixed), `None` for missing/oversized/undecodable state `routes.py:996-1015`; reauthentication rollback).

vs slice18: W `_valid_csrf` "two cases" is gone (no count written). W A moves here from architecture as a new wording (`:32`). New W: the 17-endpoint count. The `_google_link_branch` claim was written again and removed (#39, borderline right) and its true follow-up chained away again (#40, false): **the #41 shape recurs**, through a demonstrative opener. The "lost state … replay" V is now C.

Broken text: `:181` uncited paragraph (tail cut). Error Handling Sources lines sit directly under their paragraph without a blank line (layout as written; joined on render).

### component--modules-tasks.md (n 108: C 102 / W 1 / V 5)

Removals: 2 meta (#50 the clause ", so this page does not describe the other folders", #51 "The context shows no symbols in it."; right). 3 duplicate (#52 "The tasks module has four files in this run.", #53 "`modules/tasks/public.py` is the facade and holds most of the logic.", #54 the seed/erasure/`__init__` sentence: written twice in `pre_check_pages` (Purpose and Key Files); the Purpose copies went, the Key Files copies stay at `:41`; right). 1 file_attribution (#55 "It provides owner-scoped export pages with fence validation, and it lazily re-exports `register_task_tools`."; **false**: "It" is `modules/tasks/public.py` (pre-check: "`modules/tasks/public.py` is the main file. It provides …"), which has `export_page`/`validate_export_fences` and the lazy re-export map `"register_task_tools": "modules.tasks.tools"` + module `__getattr__` (`modules/tasks/public.py:62-67`). The Z4 file-attribution rule saw a symbol defined in `tools.py` and did not honour the verb "re-exports". The lazy re-export fact is lost from the wiki (slice18 had it); the export-pages half survives in bullet `:31`). Tail cut 1: the service-guard table stops after 4 rows (the cut row began "| `get"); slice18 had 13 guard rows, so 9 guard facts are not on the page (no broken text: the partial row was dropped).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :56 | "`create_task_in_uow` creates tasks and reconciles goals, and it validates entity and goal references." | New, low impact, model paraphrase (misattribution). `create_task_in_uow` validates references and adds the row but never reconciles (`modules/tasks/public.py:390-445`); `create_task` calls `goal_public.reconcile_task_milestone` after it (`:465-474`), as `:116` on this page says. |

V: `:25` "This run covers two of the 23 folders there (goals and tasks)." (run meta; count right); `:41` "The tasks module has four files in this run." (run meta; the folder has more: `models.py`, `routes.py`, `schemas.py`, `tools.py`, `descriptor.py`); `:108` "The model declares associations to the owner, goals, and workspaces." (foreign keys only; slice7-18 V); `:116` "`create_task_in_uow` performs a lookup and then calls `session.add(task)`." (the lookup runs only with an idempotency key, `:410-426`; slice17-18 V); `:176` guard row "`_task_goal_locator` \| the locator is `None` and the lookup finds no matching row" (slice18 V).

Checked and correct (examples): Purpose and 7 bullets (as slice18); key-file table and paragraphs (`_current_entity_projection` via `entities.get_entity_refs` `:299`; `list_due_within` "for the automations due sweep" `:1084-1086`, caller `modules/automations/producers.py:289`; seed "IDs are stable per workspace", flush, no commit `seed.py:106-150`; `erasure.py` registers models via `from . import models` and exposes `ERASURE_TABLES` `erasure.py:9-14`); 5 routes; descriptor `emitted_events = ("task.created", "task.updated", "task.deleted")` declared only (`descriptor.py:25`); `detach_goal_tasks` 5 sentences; `_admit` "typed scopes labelled ``task workspace``, admin viewers read-only", `ALL_SCOPE_TYPES`, `admin_read_only_on_lock=True`, no commit (`public.py:91-114`); model columns; web `Task` mirror; schema DTOs; `create_task` order (`_admit` lock → `_locked_goal_ids` → `create_task_in_uow` → `reconcile_task_milestone` → `commit_with_replay` → `get_task` `:448-484`); `validate_entity_references_for_write` `LookupError` → `ValueError`; revision; soft delete tombstone; `list_tasks` keyset and local-day view (`:688-750`); `_task_goal_locator` lock-free read; seed skips live or tombstoned rows ("Existing live or tombstoned owner rows keep their edits and revision" `seed.py:114-115`); tools; Error-Handling paragraph, 8 schema rows, validators; guard rows 1-3 (`ValueError("Invalid task materialization idempotency scope")` `:411-413`; `TaskConflict("task_id_conflict")` `:414-426`).

vs slice18: W `accepted_task_results` merged row is gone (the guard table is cut before it). New W: the `create_task_in_uow` "reconciles goals" misattribution. The duplicate check now works across sections (#52-#54).

Broken text: none on the page. Content loss from the tail cut (9 guard rows) and from #55.

### component--modules-goals.md (n 114: C 106 / W 1 / V 7)

Removals: 1 meta (#49 "The context lists no key symbols for it."; right). No tail cut. `retried_repetition` (the run retried this page for repetition): the only repeat left is the descriptor near-duplicate `:52` vs `:24` (as slice18 `:58` vs `:24`).

W:
| Line | Statement | Source evidence |
|---|---|---|
| :24 | "The web UI for goals sits separately under `apps/web/src/modules/`, and session persistence is kept private to `core/auth`." | Item A (carry-over), third site, as a trailing clause. The exclusive check took four "private to `core/auth`" sentences on other pages but not this one ("kept private"). Session rows are written outside `core/auth`: `apps/worker/main.py:487` `delete(AuthSession).where(AuthSession.token_hash.in_(expired))`; 23 non-test files outside `core/auth` reference `AuthSession`. |

V: `:24` "This run includes the goals and tasks folders from `modules/`." (run meta); `:52` three descriptor sentences (near-duplicate of `:24`, slice18 V); `:85` "It has no relations to other tables." (no `relationship()`, but `owner_id`/`workspace_id` foreign keys; slice11-18 V, now worded more strongly); `:108` "Writes happen in a few distinct places." (intro); `:138` table intro.

Checked and correct (examples): Purpose and 7 bullets; `lock_owned_goal_links`, `references_fit_goal_bound`; 6 routes; `_admit` 6 sentences ("typed scopes labelled ``goal workspace``", `admin_read_only_on_lock=True` `public.py:98-109`); model columns and the 12-row field table (`goals/models.py:86-110`); write paths (`create_goal` add, `update_goal` via `commit_with_replay`, `delete_goal` `session.delete(goal)` `:829` (goals are hard-deleted, so the Z5 soft-delete rule rightly stays silent), `reconcile_task_milestone`, `accept_plan` `goal.milestones = milestone_values` `:1089`, replay idempotency); reads "workspace-scoped queries" (the slice18 W "filter on … the owner" is not written); `list_deadlines_within` `:1221`; tools delegate; seed docstring facts; export digests; `GoalCreate` title 1-500, progress 0.0-100.0, 100 milestones, `unique_milestones`, combined bound and unique `entity_ids` (`schemas.py:30-58`); `patch_has_mutation`; `PlanProposal`; all 15 guard rows (spot checks: `accept_plan` "at most 100 unique entities" `:1072-1074`; `_replay_accepted_plan` `idempotency_key_reused` `:867-872`; `validate_export_fences` owner/kind/`len(fences) > 100` `:239-240`); `validate_export_fences` returns `GoalExportValidation(valid=False, reason="snapshot_count_changed")` on a count mismatch (`:247-250`); `_admit_seed` `TypeError`/`ForbiddenError`/`TypeError` (`seed.py:18-27`).

vs slice18: W "Reads filter on `workspace_id` and the owner" is gone. New W site: item A as a clause. The slice18 tail-cut uncited paragraph is gone (every paragraph is cited).

Broken text: none. `:22`, `:25`, `:53`, `:56`, `:59`, `:62` Sources lines sit directly under their paragraph (layout as written).

### component--apps-web-modules-account.md (n 52: C 48 / W 0 / V 4)

Removals: 1 meta (#56 "The context records no endpoints, events, or calls that it exposes itself."; right). 1 exclusive (#57 "The web UI modules are separate from the server modules, and session persistence stays private to `core/auth`, so this component works through the account APIs and does not own session storage."; right, item A). 1 guard (#58 "When it is not, they run `return` and exit silently.") and 1 dangling (#59 "This early return does not produce an error, and callers do not receive one."): **both right**, item D (eleventh and twelfth wording): under `!latest` both `discardAndReload` and `retryLoad` call `setReloadError(true)` before `return` (`apps/web/src/modules/account/preferences-dialog.tsx:641-644`, `:664-667`), rendered as `t('conflictReloadFailed')`; #59 is chained to #58 but is itself the same W, so the chain is right here. 1 count (#60 "This component consumes four HTTP endpoints."; right, W: the module also calls deletion status/preview, the Google routes and `/reauthenticate`, slice17 #56). 1 sources-merge (#61; right). No tail cut.

W: none.

V: `:28` "This run covers that folder within `apps/web/src/modules/`, alongside the goals and tasks folders." (run meta); `:75` "`AccountDeletionIntro` sends `GET /api/v1/exports/json` to review what account deletion will remove before the user confirms it." (a download link `<a href="/api/v1/exports/json" download=…>`, `account-deletion.tsx:50-54`; slice8-18 V); `:97` "The source does not show how the view model refreshes `status` …" (source meta); `:103` "The table lists each rule, the symbol that enforces it, and its constraint." (table intro).

Checked and correct (examples): Purpose 3 sentences; 8 bullets; `deletion-api.ts` submit, status, receipt fallback; `skin-picker.css`; `index.ts` seven re-exports; 3 endpoint bullets; the three `GoogleLinkControls` paragraphs (`google-link.tsx:53-97`); 5 validation rows (`confirmation === 'DELETE'` `account-deletion.tsx:158`; 80 `preferences-dialog.tsx:258`; 128 `account-deletion.tsx:102`; 12 at `change-password-dialog.tsx:71`, `:73`; `password.mismatch` `:127`); `:115` the `latest` checks (true as left); `readAccountDeletionStatus` throws on `!response.ok`; status details (404 `noReceipt`, `status.unavailable`, retry until `succeeded`).

vs slice18: W D is **gone**: written twice and removed both times by the Z5-widened silent-claim guard (#58) and the chain (#59). The count claim was removed again (#60, now by the count check). Item A was written and removed (#57). The page is W-free.

Broken text: `:72-74` the Interfaces heading is followed by two blank lines and then the list (the intro sentence above the list was #60; slice18 had fixed this gap). Below the 3-blank threshold; cosmetic.

### component--apps-web-modules-goals.md (n 66: C 56 / W 0 / V 10)

Removals: 4 meta (#62 the clause ", … this page covers only the web goals folder and not the server, the core auth layer, or the tasks module", #63 "The context lists these as calls this component consumes.", #64 "It does not list any endpoints or events that this component exposes." ("It" is the context; meta itself), #65 "The context does not name the caller for these two form writes, so this page does not specify which hook or handler invokes them."; right). No tail cut.

W: none.

V: `:23` "… and the review UI for AI plan proposals" (AI unverified); `:27` the two navigation sentences; `:42` "Reviews AI-proposed plans in `ProposalReview` …" (AI unverified); `:53` both sentences (near-duplicate of `:23` sentences 4-5, barrel "main entry point" and the four re-exports, almost word for word); `:80` "Reads go through `getGoal`." (over-narrow: `GoalList` reads with `fetchGoals`; slice12-18 family) and "Each component calls these functions directly, so the server stays the source of truth." (they go through React Query); `:100` "Deadline values on AI proposal items must end in `Z` or a `±HH:MM` offset." (AI unverified; the regex fact is right) and "… and the proposal's `tasks` list is also checked by a UI-layer custom validation" (fact-label wording; slice18 V).

Checked and correct (examples): Purpose sentences (barrel re-exports `index.ts:1-6`); "Web UI modules are kept separate from server modules" (true; no web file imports server code); 5 bullets (delete dialog rendered only when `!isAdminViewer` `goal-detail.tsx:466`; `GoalForm`; `GoalList` keyword, cursor and ID modes; 5 wrappers with CSRF; `asciiProgressBar` 10 cells clamped); `goal-skin.css`; six endpoints and 6 rows (`api.ts:13`-`:79`); `:82` reads/writes (`getGoal` `proposal-review.tsx:358`, `:371`; `useQuery` `goal-detail.tsx:328`, `refreshCurrentGoal` `:360`; `deleteGoal` `:289`, `updateGoal` `:307`); form writes (`goal-form.tsx:277`, `:287`); `CurrentGoalReview`; `types.ts`, `public-api.ts`; Error Handling (title 500 + required; progress 0-100; milestone 500 incl. draft; add disabled at empty/100 and `addMilestone` cap; the three `refreshCurrentGoal` handlers incl. `setCurrentGoal(null)`, `ownerFailureKey(error, 'goal.ownerMissing', 'goal.readFailed')` and the `accept.variables?.goalId` target `proposal-review.tsx:366-377`; `AcceptError`; `GoalReadStatus`).

vs slice18: W E2' ("This page follows the shared architecture, in which each feature has a web UI module … paired with a separate backend module") is **not written** this run (no "each feature … web … backend" sentence on any developer page or in `pre_check_pages`), so the Z5 generalisation check had nothing to fire on. The run-meta sentences of slice18 (`:27`, `:31`, `:80`, `:101`) are gone (removed or not written). AI-unverified: 3 sites (slice18 4).

Broken text: none.

### component--apps-web-modules-tasks.md (n 76: C 66 / W 0 / V 10)

Removals: 1 meta (#66 "The context lists no events the component exposes and no other external calls."; right). 1 duplicate (#67 "The module's public entry point is `apps/web/src/modules/tasks/index.ts`.", twin `:60`; right) and 1 dangling (#68 "It re-exports the module's public API and the `TaskDetail`, `TaskForm`, and `TaskList` components.", chained to #67; right as a duplicate of `:60` sentence 2, nothing lost). 1 caller (#69 "`TaskFields` uses a case-insensitive form, while `handleSubmit` uses a form without the flag."; **right**, W: both carry the `/i` flag, `task-form.tsx:108` and `:287`) and 1 dangling (#70 "Both require a `Z` or numeric offset at the end of the value.", chained to #69; true, but stated at `:112` and in the table, so nothing lost; right as V duplicate, the slice18 #11 precedent). 6 sources-merge (#71-#76; right, each under its own paragraph). No tail cut.

W: none.

V: `:24` "Web UI modules are kept separate from server modules, so the server side of tasks is documented on the [Tasks Server Module] page." (navigation) and "This page covers only the tasks folder …" (page meta); `:28` "Other modules import only from this file." (**dangling**: its lead sentences were #67/#68; "this file" now has no referent in the paragraph); `:70` "… which is the component's only listed outbound dependency" (context meta); `:86` "The type declares no relations." (slice17 V back); `:90` "The model associates each task with an owner, with goals, and with workspaces." (foreign keys only); `:106` "The module's public entry point, `apps/web/src/modules/tasks/public-api.ts`, re-exports the API client functions and task types." (it re-exports `fetchTasks` and `getTask` only, `public-api.ts:3`; and `:60` names `index.ts` as the public entry point; slice9-18 V); `:112` "The guard returns an error outcome when …" (it only returns; "error outcome" is fact-label wording, slice17 V); `:116` table intro; `:129` "The `dueAt` pattern appears twice." (**orphan intro**: the two sentences that compared the patterns were #69/#70).

Checked and correct (examples): Purpose; 8 bullets (views `'inbox' | 'today' | 'upcoming' | 'blocked' | 'completed' | 'all'` `types.ts:6`; `useTaskToggle`; admin read-only; delete confirmation with revision; form fields and expected revision; 5 wrappers + `fetchTasksByIds` 100 unique, batches of 4; `dueLabel`; types); `index.ts`; `fetchTasks` 3 sentences; five endpoints and 5 rows; web `Task` fields; server model defaults; shape differences and 5 rows; `public-api.ts` "no functions and no state" and the component-graph comment; `handleSubmit` four conditions (`task-form.tsx:287`); 6 constraint rows; both `refreshCurrentTask`; `TaskReadStatus`; `TaskDeleteError`.

vs slice18: W E2' ("each feature has a web UI module and a backend module") is not written. The slice18 V "Its only listed dependency …" returns as `:70`. The wrong flag claim was written and rightly removed (#69), but the two removals leave two broken leftovers (`:28`, `:129`).

Broken text: `:28` dangling sentence (referent removed by #67/#68), `:129` orphan intro (its content removed by #69/#70). Both are chain leftovers: the chain removed the sentence after a removal but not the sentence before it (`:129` precedes #69) or the third sentence of the run (`:28`).

### key_flows.md (n 122: C 108 / W 2 / V 12)

Removals: 1 meta (#77 the clause ", so this page does not describe them"; right), 3 sources-merge (#78-#80; right), 1 tidy (#81 the empty heading "### Session management"; right: the tail cut ("`auth_session…") took the whole session-management flow, so its heading was left empty). No soft-delete, stored or guard fire on this page.

W:
| Line | Statement | Source evidence |
|---|---|---|
| :94 | "Before the session is issued, `lock_account_admission` reads the owner and any existing session." (inside the login paragraph) | New, low impact, model paraphrase. No login or session route calls `lock_account_admission`; its callers are `core/workspaces/access.py:273`, `core/workspaces/public.py:112` and `modules/settings/_settings/common.py:231` (grep at `31d120c`), and its docstring places it "before workspace/membership/resource locks in a fresh short transaction" (`core/auth/public.py:207-220`). Slice18 stated the lock without a timing and was C. |
| :134 | "`create_task_in_uow` and the update path reconcile the task with its goal, and deletion is a soft delete guarded by revision fencing." | Second site of the modules-tasks `:56` item: `create_task_in_uow` does not reconcile (`modules/tasks/public.py:390-445`); `create_task` and `update_task` do. The soft-delete half is right. |

V: `:24` "Each flow is described in four parts …" (page meta; now consistent, slice18 said "five views" and listed four) and the reading-order sentence; `:28` four run-scope sentences ("This run covers …", "Other folders are not described here.", "Scheduled jobs and messaging appear in the page summary, but this run includes no source material for them." (the deletion sweep is a scheduled job and is described at `:65`), the Configuration pointer); `:40` table intro; `:53` "… which accepts an AI-proposed plan" (AI unverified); `:65` "The page's actor list includes a Timer, which is consistent with a scheduled sweep." (context meta); `:84` "`create_task_in_uow` first checks for an existing task under the given conditions" (only with an idempotency key; slice17-18 V); `:134` "Export pages are validated with fences and cursors before they are returned." (`export_page` returns without `validate_export_fences`; slice17-18 V); `:169` "`deletion_status` projects progress from unexpired deletion receipts …" (the unexpired lookup is `receipt_operation`, `deletion_service.py:42-56`; slice11-18 V).

Checked and correct (examples): all route mentions (2 bootstrap, 4 sign-in, 6 session rows, 6 goal, 5 task, 2 account, 3 deletion); sweep purge + four pending + `erase_account_data` per stage; goal flow (`getGoal` `useQuery`, `updateGoal`/`deleteGoal` mutations, `create_goal` add, `delete_goal` `session.delete` `goals/public.py:829`, tools); proposal review reads and `goal.milestones = milestone_values`; `update_task` revision; "`delete_task` loads the task and updates it through attribute assignment" (the slice18 W "before the row is removed" is not written; no Z5 soft-delete fire was needed); `reconcile_task_milestone` 3 sentences; bootstrap provisioning and recovery; `_login_verify`; `revalidate_account_session`, `last_seen_at` touch; Error Handling 33 statements (`_account_session` 401 cases and `get_active_account` rollout rule; `_lock_auth_session` `with_for_update(nowait=True)`, `55P03` → 409 "Authentication state changed; retry the request", 401 for missing/foreign/expired `routes.py:433-493`; reauthentication 403 for missing, future or > 5 min `:425-430`; `_authorize_owner_write` messages; `authorize_account_erasure`; `_call`; `update_task` "due_date and due_at are mutually exclusive", "title cannot be cleared", "completed_at is only valid for a done task" `tasks/public.py:613-629`; goal guards); State Changes (`_calculate_progress`; `_lock_goal`; `finalize_account_erasure` order `authorize` → `default_workspace_id = None` → flush → `finalize_account_workspace_erasure` → delete `AuthSession` → delete `GoogleIdentity` → account-1 tombstone or `session.delete(owner)` → `succeeded`/`complete`, `expires_at` = completion + 7 days `deletion_worker.py:18-57`; 9 diagram edges; tombstone fields; auxiliary erasure).

vs slice18: W `delete_task` "before the row is removed" is not written (wording changed to "updates it through attribute assignment", C). The goal-progress "stored" carry-over is not written (no stored fire). Two new W. Run-scope talk: 5 sentences (slice18 7). The agent-tool flow of slice18 (lost to its tail cut) is now folded into the goal/task paragraphs; the session-management flow is lost to this run's tail cut.

Broken text: none on the page (the empty heading was removed by #81). Sources lines in Entry Points and Error Handling sit directly under their paragraph (layout as written).

### configuration.md (n 26: C 20 / W 0 / V 6)

Removals: 8 meta (#88 "It covers only what the provided context supports.", #89/#90 the table intros, #91 "The context does not give their defaults.", #92/#93 the two build-meta sentences, #94/#95 the environment-meta sentence and clause; right). **#91 is the #62 test case and the Z5 fix holds**: the next sentence "These include `public_origin` …, `secure_cookies` …, and `session_idle_hours` …" (`:46`) is kept, bound to the kept "Some values are read from the `Settings` object rather than defined as constants." 7 `sources` (#82, #86, #87 "none (no matching entries in the provided context)", #96 the build-search remark: right; #83 the plain-text table cite list: converted into the linked line at `:48`; **#84 and #85, the plain-text cite lists of the throttle paragraph (`routes.py:176-178`, `dependencies.py:63-77`) and of the Settings paragraph (`dependencies.py:49-51`, `deletion_routes.py:42-55`, `dependencies.py:109-146`), were dropped, not converted**: those two paragraphs lose their cites, and the one linked line left (`:48`, the table's 18 constant cites) sits under the Settings paragraph it does not support). Pre-check Sources lines were plain text (no `[file](…)` links) on this page only; the Purpose, Build and Environments lines on the final page cite files the pre-check did not (`service.py:1-32`, `dependencies.py:1-218`).

W: none.

V: `:24` both sentences (page meta); `:39` row "`ERASURE_OWNER` \| No default in context" (it is `AccountErasureOwner(ERASURE_TABLES)`, `goals/erasure.py:14`; context meta in a cell); `:40` row "`multi_workspace_enabled` \| No default in context \| `modules/goals/tools.py:67`" (a `Settings` field read there, not defined there); `:52` "Not covered by the indexed sources." (meta); `:58` "The settings described above are read at runtime." (vacuous residue of the removed environment meta).

Checked and correct (examples): 16 constant rows (as slice18, incl. goals `enabled` `True` `descriptor.py:16`, `erasure_order` 60 `:39`, tasks `id` "tasks", `version` "1.0.0" `descriptor.py:12-14`; so the overview #9 facts survive here); throttle and CSRF sentences; the three `Settings` values (`_origin_allowed` "after trimming trailing slashes" `dependencies.py:49-51`; `secure` flag; `session_idle_hours`).

vs slice18: false removal #62 does not recur (Z5 item 1). The orphan intro of slice18 (`:51`) is gone. `multi_workspace_enabled` is now a table row (slice18 had it only in prose).

Broken text: **Sources misplacement** (`:48`: the table's cite line under the Settings paragraph; the throttle and Settings paragraphs uncited after #84/#85). `:52`/`:54` and `:58`/`:60` Build and Environments carry a Sources line for a sentence that states there is nothing to cite.

### Index pages (n 10: C 7 / W 1 / V 2)

- `index--overview` (1): C (the owner-scoped workspace, web UI, REST APIs, agent tools, auth and account deletion).
- `index--architecture` (1): "Explains the modular, module-based layout in which each feature module exposes a public facade and registers descriptor metadata with core, web UI modules are separate from server modules, and session persistence is private to core/auth." **W** (item A, fourth site; the exclusive check does not read index labels). Also "each feature module … registers descriptor metadata": `modules/knowledge/` has no `descriptor.py` (22 of 23), a near-true generalisation. The slice18 E2' label ("each feature has a web UI module … and a backend module") is gone.
- `index--components` (6): core auth C; goals C; tasks C; web account C; web goals V ("AI plan-proposal review UI", AI unverified); web tasks C.
- `index--flows` (1): "… scheduled jobs, and messaging." V (no messaging on the page; key_flows `:28` says the run has no source for it).
- `index--operations` (1): C.

No `apps/web/modules` (without `src`) string on any page (grep, 0 hits; controller agrees).

## Totals (Task 1)

| Run | n | C | W | V |
|---|---|---|---|---|
| slice17 | 968 | 88.3 % (855) | 1.03 % (10) | 10.6 % (103) |
| slice18 | 961 | 87.3 % (839) | 1.04 % (10) | 11.7 % (112) |
| **slice19** | **931** | **90.0 % (838)** | **1.07 % (10)** | **8.9 % (83)** |

Per page (n C/W/V), slice19 vs slice18:

| Page | slice18 | slice19 |
|---|---|---|
| overview | 82 65/1/16 | 81 69/2/10 |
| architecture | 141 127/1/13 | 147 134/1/12 |
| core-auth | 131 120/1/10 | 129 122/2/5 |
| modules-tasks | 114 103/1/10 | 108 102/1/5 |
| modules-goals | 100 92/1/7 | 114 106/1/7 |
| web account | 54 49/1/4 | 52 48/0/4 |
| web goals | 85 72/1/12 | 66 56/0/10 |
| web tasks | 73 68/1/4 | 76 66/0/10 |
| key_flows | 140 114/1/25 | 122 108/2/12 |
| configuration | 30 22/0/8 | 26 20/0/6 |
| index | 11 7/1/3 | 10 7/1/2 |

W sites (10):

| Item | Sites | Page:line (final) | Kind |
|---|---|---|---|
| A session persistence "private to `core/auth`" / "only through `core/auth/public.py`" | 4 | architecture `:170` (table cell), core-auth `:32`, modules-goals `:24` (clause), `index--architecture` | carry-over (slice8-18); the prose copies were removed rightly by the exclusive check (5 removals), these 4 escaped it |
| `create_task_in_uow` "reconciles goals" | 2 | modules-tasks `:56`, key_flows `:134` | new |
| "17 HTTP endpoints" (table has 18) | 1 | core-auth `:99` | new, count |
| `onClick` accepts / `onConfirm` asks for confirmation (inverted) | 1 | overview `:125` | new |
| "The deletion worker stores only SHA-256 digests …" | 1 | overview `:59` | new, misattribution |
| `lock_account_admission` "before the session is issued" | 1 | key_flows `:94` | new |

Reading: W 1.07 % (10/931), flat against slice17/18 (1.03/1.04 %) and one site over the bar (9 sites would be 0.97 %). All four slice18 one-off W are gone (`ProposalReviewHeader`, goal owner filter, merged guard row, `_valid_csrf` count), the three E2' sites are not written, D and the soft-delete W were removed or not written. The W budget is now item A (4 sites, the exclusive check's blind spots) plus six one-off paraphrases. C rises 2.7 pt and V falls 2.8 pt: run-scope talk is down (about 12 sentences, slice18 about 20) and AI-unverified mentions are down (7 sites, slice18 9). n is 30 lower, mostly key_flows (session flow lost to the tail cut) and web goals.

## Task 2: removed units

96 removed units (slice18 64): meta 30, sources-merge 18, tidy 16, `sources` 8, exclusive 5, duplicate 5, label 4, dangling 4, guard 2, identifier 1, file_attribution 1, count 1, caller 1.

| # | Page | Check | Verdict |
|---|---|---|---|
| 4-8, 27-33, 49-51, 56, 62-66, 77, 88-95 | several | meta (30) | right (run/page/context meta; #64 "It does not list …" is context meta itself) |
| 41-48, 61, 71-76, 78-80 | core-auth, web account, web tasks, key_flows | sources-merge (18) | right; every merged line stays under its own paragraph |
| 11-22 | overview | tidy | right (list-form cites, not in `pre_check_pages`; Repository Layout now has a Sources line) |
| 23 | overview | tidy | right (run meta "The source material for this run includes only some folders …") |
| **24, 25** | overview | tidy | **false**: two true Purpose paragraphs (5 sentences) removed whole because the label strip (#1-#3) left them ending in a bare "Sources:"; `## Purpose and Scope` is left empty |
| 81 | key_flows | tidy | right (empty heading after the tail cut) |
| 26, 82, 86, 87, 96 | architecture, configuration | `sources` | right (separator line; "none (no matching entries …)" lines; a search remark) |
| 83 | configuration | `sources` | right (plain-text cite list converted to links, but placed under the wrong paragraph) |
| 84, 85 | configuration | `sources` | no statement lost, but the plain-text cite lists were **dropped instead of converted**: two paragraphs uncited |
| 10, 36, 37, 38, 57 | overview, architecture, core-auth, web account | exclusive | right (item A wordings) |
| 34, 52, 53, 54, 67 | architecture, modules-tasks, web tasks | duplicate | right (twins on the same page) |
| 1, 2, 3, 35 | overview, architecture | label | right to strip (`[C1]()` labels, `` `table:http_endpoints` ``); #1-#3 set up the false tidy removals, #35 left "… on the page as." |
| **40** | core-auth | dangling | **false** (chained after #39; see below) |
| 59 | web account | dangling | right (item D wording, itself W) |
| 68, 70 | web tasks | dangling | right as duplicates (facts stated at `:60` and `:112`); leave broken neighbours (`:28`, `:129`) |
| 39 | core-auth | guard | right, borderline (drops the docstring's malformed-owner-id exception) |
| 58 | web account | guard | right (item D, "exit silently") |
| **9** | overview | identifier | **false** (`id=tasks` rendering of `id="tasks"`; all four descriptor values right) |
| **55** | modules-tasks | file_attribution | **false** ("it lazily re-exports `register_task_tools`" is true of `public.py`) |
| 60 | web account | count | right (W, the module calls more than four routes) |
| 69 | web tasks | caller | right (W, both regexes carry `/i`) |

**False removals: 5 of 96** (5 of 78 non-merge, 6.4 %); slice18 2/64. Bar (<= 2) **not met**.

True facts lost:
- #24/#25: the overview Purpose (owner-scoped workspace; web UI, REST, agent tools, auth layer with deletion; CRUD; password/Google sign-in; session management; resumable erasure). The same facts are on `index--overview` and spread over other pages, but the overview opens with an empty section.
- #9: goals `enabled=True`, `erasure_order=60`, tasks `id`, `version`. Not lost: all four are rows of the configuration table.
- #40: the six `return None` exits of `_google_link_branch` (malformed owner id, subject linked to another owner, missing owner, changed session hash or inactive account, subject/identity mismatch; `core/auth/routes.py:942-979`). **Lost**: no other page states them.
- #55: `modules/tasks/public.py` lazily re-exports `register_task_tools` (`:62-67`). **Lost** (slice18 had it).

Recurrences:
- **#41 (true follow-up chained after a removal): recurs once, #40.** The guard took #39, and the chain took the next sentence "Those checks cover …". Z5's `_own_follow_up` keeps a follow-up only with the same pronoun or "It/They also …" after a code subject; the model wrote a demonstrative noun phrase this time, so the exemption did not apply. The "It also" form Z5 targeted was not written, so that fix is untested live.
- **#62 (`strip_meta` chain): does not recur.** Configuration #91 ("The context does not give their defaults.") was removed and the next sentence "These include `public_origin` …" was kept (the earlier kept sentence carries the referent), as Z5 item 1 intended.
- New false-removal shapes: tidy whole-line removal of a paragraph ending in "Sources:" after a label strip (#24, #25); identifier check on a `name=value` rendering (#9); file-attribution check ignoring the verb "re-exports" (#55).

Citation problems (5, judged): architecture `task-detail.tsx:357` and `:405` are right for their sentence (edit form and delete dialog render only when `!isAdminViewer`); the checker took `toggleMutation` from the previous sentence of the same paragraph. modules-tasks `tools.py:42-51`, `:74-82`, `:85-101` point at the `_list`, `_create`, `_update` tool handlers named by the bullet's content, not at `register_task_tools` (`:135`); the bullet also cites `tools.py:1-234`, which covers it. Imprecise, not wrong.

## Task 3: Z5 live checks

| Z5 item | Fired? | Verdict |
|---|---|---|
| 1 chain referent rule | `strip_meta` chain: kept "These include …" (configuration); dangling chain fired 4 times | **Half held.** #62 fixed live. The guard chain still removed a true follow-up (#40) because the follow-up opened with "Those checks", which `_own_follow_up` does not cover. The 3 other chain fires are right (#59 D, #68 and #70 duplicates), but #68/#70 leave a dangling and an orphan neighbour (web tasks `:28`, `:129`). |
| 2 no empty "()" after a label strip | #35 | **Held for "()"** (0 empty parentheses on 15 pages). **Same defect in a new shape**: the label strip plus the meta clause removal left "The full method, path, and handler table is already on the page as." (architecture `:88`). |
| 3 "each feature has a web module and a backend module" | 0 | **Not tested live.** No such sentence was written (pages and `pre_check_pages` grep). The nearest generalisations ("Each feature is a module that … registers descriptor metadata with core", architecture `:26`; the index label "each feature module exposes a public facade and registers descriptor metadata") have no web/backend pair and are rightly outside the rule; both are near-true (22 of 23 `modules/*` have `descriptor.py`; `modules/knowledge/` has none). No wrong fire. |
| 4 `_SILENT_CLAIM` ("without reporting an error", "no failure signal") | D removed via #58 (guard, "exit silently") + #59 (chain) | **Held for item D** (web account is W-free). The two Z5 phrases themselves were not written, so the widening is untested live. Must-not-fire held: core-auth `:81` "so they do not silently disappear" (true, failed operations are retained) is kept. |
| 5 soft-delete "row is removed" | 0 | **Not tested live, no wrong fire.** No "row is removed" claim for a soft-deleting function was written (key_flows now says "`delete_task` loads the task and updates it through attribute assignment"). Must-not-fire held on 4 sites: modules-tasks `:124` tombstone, modules-goals `:108` and key_flows `:72` `delete_goal … session.delete` (goals are hard-deleted, `goals/public.py:829`), key_flows `:157` "For every other owner, the row is deleted" (`session.delete(owner)`, `deletion_worker.py:49`). |
| 6 Sources realign (concern 3: overview Main Flows) | — | **Held; concern 3 did not materialise.** Overview Main Flows and architecture Endpoints have every Sources line under its own paragraph (already so in `pre_check_pages`; the model did not shift them this run), and the goals group is whole with its own line (`:111`). No wrong move seen. A misplacement remains on configuration (`:48`), caused by the `sources` conversion (#83-#85), not by realign. Architecture Purpose lines (`routes.py:634`, `:28`, `:36`) fit no paragraph (model cites, in pre-check). |

## Task 4: broken-text classes

| Class | slice18 | slice19 |
|---|---|---|
| Raw labels (`[Cn]`, `table:…`, `[context:…]`) | 0 | 0 (#1-#3, #35 stripped) |
| Glued names | 0 | 0 |
| Bare "Sources:" | 0 | 0 on the pages (the three Purpose paragraphs that ended in one were removed whole: #24/#25 false) |
| Dangling openers/referents | 0 | **2** (architecture `:88` "… on the page as."; web tasks `:28` "Other modules import only from this file.") |
| Orphan list intro | 1 | **1** (web tasks `:129` "The `dueAt` pattern appears twice."; configuration `:51` of slice18 fixed) |
| Empty parentheses | 1 | 0 |
| Empty section (new) | 0 | **1** (overview `## Purpose and Scope`) |
| Blank-line runs (3+) | 0 | 0 (one 2-blank gap, web account `:73-74`) |
| Sources misplacement | 9 lines on 2 pages (model shift) | overview and architecture Endpoints **aligned**; **configuration `:48`** (table cites under the Settings paragraph; throttle and Settings paragraphs uncited, #84/#85); architecture Purpose `routes.py:634` lines fit nothing (model) |
| Uncited paragraphs in cited sections | 5 | 3 (core-auth `:181` tail cut; configuration `:44`, `:46`) |
| Truncated tails | 5 | 4: overview trailing Sources line (harmless; the Repository Layout line is whole); core-auth last Data paragraph lost (`:181` uncited); modules-tasks guard table stops after 4 rows (slice18 13; page ends cleanly); key_flows session-management flow lost (empty heading removed by #81) |

Not met: dangling (2), orphan intro (1), empty section (1), Sources misplacement (configuration), uncited paragraphs (3), and the content lost to 3 tail cuts.

## Task 5: remaining W by cause

| Item (sites) | Source evidence (short) | Class |
|---|---|---|
| A (4) | `apps/worker/main.py:487` `delete(AuthSession)…`; `modules/tasks/public.py:25` `from core.auth.models import Owner`; 23 non-test files outside `core/auth` reference `AuthSession`, 28 import `core.auth.models` | **rule-catchable**: the exclusive check already removes the prose form (5 right removals); it misses a trailing clause ("kept private", modules-goals `:24`), the "only through the public facade" wording without "private" (core-auth `:32`), table cells (architecture `:170`) and index labels |
| 17 endpoints (1) | the page's own table has 18 rows; 15 `@router` lines in `routes.py` + 3 in `deletion_routes.py` | **rule-catchable**: "exposes N endpoints" vs the rows of the table that follows (the count check fired on web account #60 but does not compare with a table) |
| `create_task_in_uow` reconciles (2) | `create_task_in_uow` has no `reconcile` call (`tasks/public.py:390-445`); `create_task` calls it (`:465-474`) | model paraphrase (a caller-fact rule "X <verb>s Y" would need verb-to-function mapping; not reliable) |
| `onClick`/`onConfirm` inverted (1) | `onClick` → `setConfirm(true)` (`proposal-review.tsx:413-416`); `onConfirm={(value) => accept.mutate(value)}` (`:432`) | model paraphrase |
| deletion worker SHA-256 (1) | `_hash` in `dependencies.py:44-46`; `receipt_hash=_hash(token)` in `deletion_routes.py:118`; no `_hash` in `deletion_worker.py` | model paraphrase (subject misattribution) |
| `lock_account_admission` timing (1) | callers only in `core/workspaces/access.py:273`, `core/workspaces/public.py:112`, `modules/settings/_settings/common.py:231` | model paraphrase |

Model paraphrase: 5 sites. Rule-catchable: 5 sites (A 4, count 1). Without the rule-catchable sites W would be 0.54 %.

## Task 6: verdict

- W 1.07 % (10/931): **not met** (bar < 1 %), by one site. 0.64 % without item A; 0.54 % without all rule-catchable sites. No W invents an API; all are low impact.
- False removals 5/96: **not met** (bar <= 2). Two are one new defect (tidy after label strip, #24/#25), one is the #41 shape through a demonstrative opener (#40), two are check misreads (#9 `name=value`, #55 "re-exports"). Facts lost from the wiki: the `_google_link_branch` None exits and the lazy re-export; the overview Purpose is empty.
- Broken text: **not met**: 2 dangling, 1 orphan intro, 1 empty section, 1 Sources misplacement with 2 uncited paragraphs, plus 1 tail-cut uncited paragraph.

**The developer track does not close on this live run.** Per the brief no new wave follows; the residuals below become the spec's open points. Z5 did what it could be seen to do live (#62 fixed, D removed, no "()", no soft-delete or generalisation misfire, realign stable), but three of its six items were not exercised (generalisation, the two silent-claim phrases, soft delete), and the removal pipeline produced three new false-removal shapes.

Residuals for the spec's open points:
1. Item A, session persistence "private to `core/auth`": recurs every run (tenth); the exclusive check misses clauses, "only through the public facade" wordings, table cells and index labels (4 sites here).
2. Self-contradicting counts against the page's own table ("17 endpoints" over 18 rows).
3. Model paraphrase misattribution with no reliable rule (5 sites: `create_task_in_uow` reconcile ×2, `onClick`/`onConfirm`, deletion-worker SHA-256, `lock_account_admission` timing): needs human review or a stronger model/prompt.
4. Removal pipeline false positives: tidy removing a whole paragraph that ends in a bare "Sources:" after a label strip (#24/#25); chain removal after a demonstrative "Those/These <noun>" follow-up (#40); identifier check on `name=value` renderings (#9); file-attribution check on "re-exports" (#55).
5. Removal leftovers: a removal can leave a dangling fragment ("… as."), a dangling neighbour sentence, an orphan intro, or an empty section; no check repairs or drops them.
6. Citations: plain-text Sources lists are dropped instead of converted (#84/#85), leaving a misplaced line and uncited paragraphs; tail cuts leave uncited paragraphs.
7. Tail cuts still remove content on 3 of 15 pages (core-auth Data paragraph, 9 modules-tasks guard rows, the key_flows session flow).
8. V stays near 9 % (run/context meta, AI-unverified wording, near-duplicates, foreign-key "relations" wording).
