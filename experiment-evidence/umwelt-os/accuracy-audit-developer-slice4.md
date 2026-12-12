# Accuracy audit, developer pages slice4 vs slice3

Source of truth: clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS` at `31d120c`.
Pages: `slice4-design_pages/` (new, model `claude-haiku-5-5`, engine v2) against `slice3-design_pages/` (previous).
Method, unit definition and classes: as in `accuracy-audit-slice-round6-recheck.md`, Part 2. Unit = one sentence, table row or Mermaid edge. Headings, code, file lists and Sources lines are not units. C correct, W wrong, U unverifiable, V vague (includes meta text and near-duplicates). Counts by hand, about ±5%.
Audit date: 2026-12-10. Read only. No `.env` read. No page or repo changed. This file is the only output.

Generator facts used (from `slice4-design_run_report.json`): removed identifiers 16, meta lines 16, diagram edges 0; per page: architecture 1/0, core-auth 5/0, modules-tasks 0/1, modules-goals 4/2, key_flows 3/2. Pre-removal text is not saved, so a removal can only be inferred from what it left behind.

## Task 1: the slice3 W and V items in slice4

### The 8 W of slice3

| # | slice3 W | In slice4? | Where / note |
|---|---|---|---|
| 1 | architecture.md:217 checkbox "limited to the administrator viewer" | STILL WRONG, now stronger | `architecture.md:201` "Only an administrator viewer sees the task completion checkbox"; same sentence now also says "non-admin viewers are guarded from the task edit form and delete dialog" (also wrong, was V). Code: `task-list.tsx:184` `disabled={isAdminViewer \|\| …}`; `task-detail.tsx:357` `editing && !isAdminViewer`, `:405` `!isAdminViewer &&`. |
| 2 | core-auth.md:146 "Each authenticated request refreshes `last_seen_at`" | STILL WRONG (reworded) | `component--core-auth.md:161` "Each request updates `last_seen_at`". Also `key_flows.md:92`. Code: `dependencies.py:124-133` (only with `session_idle_hours` set and >300 s, `_LAST_SEEN_TOUCH_SECONDS` line 22). |
| 3 | tasks.md:21 "It also publishes task change events." | FIXED (gone) | Purpose no longer claims it. |
| 4 | tasks.md:37 bullet "Publish task change events." | FIXED (gone) | |
| 5 | tasks.md:88 "publishes three events … one for each task change" | FIXED | `component--modules-tasks.md:92` now: declared only, no emit call, not published. Correct (`descriptor.py:25`; `public.py` passes `[]` to `commit_with_replay`). |
| 6 | tasks.md:88 `tasks.emit.task.created/updated/deleted` | GONE | No occurrence in any slice4 page (grep). |
| 7 | tasks.md:65 "`create_task_in_uow` creates tasks and reconciles goal links" | STILL WRONG (same words) | `component--modules-tasks.md:57`; also `key_flows.md:219`. `architecture.md:43` and `component--modules-tasks.md:123` state it right. Code: `modules/tasks/public.py:390-445` validates and adds; reconcile is in `create_task` `:465-474`. |
| 8 | tasks.md:172 "Fence validation does not raise." | FIXED (reworded) | `component--modules-tasks.md:166` "returns an error result instead of raising when the owner is unavailable, the count has changed, or a record's timestamps differ" — scoped correctly (`public.py:240-262`; the raise at `:225` is for invalid input and is not denied). |

Summary: 3 still wrong (#1, #2, #7), 4 fixed (#3, #4, #5, #8), 1 gone (#6).

### The slice3 V list

| slice3 V | In slice4? |
|---|---|
| architecture.md:25 meta ("This page describes…", "no description in the provided material") | CHANGED, still meta: `architecture.md:25` "This page describes how…" and "The text does not name a formal architectural pattern." |
| architecture.md:27/:41 "`finalize_account_erasure` runs after workspace cleanup" + duplicates | GONE (sentence). Duplicates remain in a new form: `architecture.md:39` repeats three sentences of `:29`; `:74` repeats `:33`. |
| architecture.md:35, :95 meta about page sections | CHANGED: `architecture.md:29`, `:47` meta about the diagram ("already on the page, so it is not repeated here"), `:104` "Endpoints: the HTTP endpoints this repository provides, grouped by resource." |
| architecture.md:81 settings row attributed to `preferences-dialog.tsx` | FIXED: `architecture.md:82` puts the preferences call under the account module. |
| architecture.md:217 edit/delete "guarded for non-admin viewers" (ambiguous) | NOW WRONG: folded into W at `architecture.md:201`; table rows `:206-207` remain ambiguous (V). |
| architecture.md:221 inverted "where `Task.deleted_at` is null" | FIXED: `architecture.md:212` "`deleted_at` is null" as a load condition. |
| core-auth.md:94 meta "declares no key symbols" | STILL: `component--core-auth.md:84` "defines no key symbols" (survives the meta rule because the sentence has a code span). |
| core-auth.md:154 "finally deletes the `Owner`" (omits account-1 tombstone) | STILL: `component--core-auth.md:186`; the tombstone case is now absent from the whole page except the recovery paragraph `:75`. `key_flows.md:122` says the same; `key_flows.md:205` (same page) states the tombstone correctly. |
| tasks.md:25 path `apps/web/modules/tasks` | STILL: `component--modules-tasks.md:25` (the generator's own component label; no such directory). |
| tasks.md:106 "association relations" | GONE. |
| tasks.md:148 "missing after it was loaded" | GONE (replaced by correct `:158`). |
| tasks.md:156 "missing for a given goal" | FIXED: `:158` "raises when the task is missing or was already removed". |
| U architecture.md:123 "AI-proposed plans" | STILL U: `architecture.md:122`. |

## Task 2: full read of the three pages

| Page | slice3 (n: C/W/U/V) | slice4 (n: C/W/U/V) |
|---|---|---|
| architecture.md | 153: 138/1/1/13 | 154: 137/3/1/13 |
| component--core-auth.md | 126: 123/1/0/2 | 131: 124/2/0/5 |
| component--modules-tasks.md | 119: 109/6/0/4 | 110: 102/3/0/5 |
| Total | 398: 370 (93.0%) / 8 (2.0%) / 1 (0.3%) / 19 (4.8%) | 395: 363 (91.9%) / 8 (2.0%) / 1 (0.3%) / 23 (5.8%) |

Every W in slice4:

| Page:line | Statement | Source evidence |
|---|---|---|
| architecture.md:173 | "Goal writes run through `GoalService`, a facade over an async SQLAlchemy session." | Routes call module functions directly: `modules/goals/routes.py:96-97, 133-134, 155-156` (`public.create_goal`, `public.update_goal`, `public.delete_goal`). `GoalService` (`modules/goals/public.py:1126`) has no caller outside tests (grep). Regression of developer-audit item #2; also `component--modules-goals.md:103`. |
| architecture.md:201 | "Only an administrator viewer sees the task completion checkbox, non-admin viewers are guarded from the task edit form and delete dialog, …" | `apps/web/src/modules/tasks/task-list.tsx:184` `disabled={isAdminViewer \|\| toggleMutation.isPending}`; `task-detail.tsx:357` `editing && !isAdminViewer`, `:405` `!isAdminViewer &&`. Admin viewers are the ones blocked. (slice3 #1) |
| architecture.md:212 | "Goal link checks and entity reference checks run only when the `multi_workspace_enabled` flag is passed through the call chain." | `modules/tasks/public.py:615` goal check runs when `"goal_id" in fields`; `:621` entity check when `"entity_ids" in fields`. `multi_workspace_enabled` is a required keyword on every call (`:575`), never a condition. |
| component--core-auth.md:161 | "Each request updates `last_seen_at`" | `core/auth/dependencies.py:124-133`, `_LAST_SEEN_TOUCH_SECONDS = 300` (line 22). (slice3 #2) |
| component--core-auth.md:221 | "`_google_link_branch` … returns `None` and rolls back when the transaction owner ID is not a plain integer, … when the owner or auth session cannot be locked" | `core/auth/routes.py:943-944` returns `None` without rollback for a non-int owner id (docstring `:938-940` says so); a session that cannot be locked raises 401/409 from `_lock_auth_session` (`:475-492`), it does not return `None`. |
| component--modules-tasks.md:56 | "They validate fences before a page is returned." (of `export_page` and helpers) | `modules/tasks/public.py:142-208` `export_page` builds fences and returns; validation is the separate `validate_export_fences` (`:211-262`), run before publication. Same claim in `key_flows.md:219`. |
| component--modules-tasks.md:57 | "`create_task_in_uow` creates tasks and reconciles goal links." | `modules/tasks/public.py:390-445` (validate, add, flush); reconcile is in `create_task` `:465-474`. (slice3 #7) |
| component--modules-tasks.md:128 | "The `list_tasks` function … reads `goal_id` through `_task_goal_locator` without locking." | `list_tasks` (`modules/tasks/public.py:736-773`) never calls `_task_goal_locator`; its caller is `update_task` (`:581`). |

U (1): architecture.md:122 "accepts an AI-proposed plan".

V (23), main ones:
- architecture.md:25 two meta sentences ("This page describes…", "The text does not name a formal architectural pattern."); :29 and :47 meta about the diagram (and the diagram shows module imports, not these calls); :33 "see the Overview page"; :104 heading-residue sentence.
- architecture.md:39 three near-duplicates of :29 (not exact, so the duplicate rule does not fire).
- architecture.md:205-207 guard table rows "Administrator viewer / Non-admin viewer" (literal condition names, read as the inverse in :201).
- architecture.md:221 `goals.enabled` (invented notation; the fact `enabled=True` is right, `modules/goals/descriptor.py:16`).
- component--core-auth.md:33 and :98 meta; :84 "defines no key symbols"; :186 "deletes the `Owner`" (account 1 is kept as tombstone, `deletion_worker.py:42-49`); :212 "Ownership checks … reject stale or mismatched state." (summary with four Sources lines and no detail).
- component--modules-tasks.md:21 "personal productivity app" (README: "Personal Intelligence OS"); :25 path `apps/web/modules/tasks`; :31 `TaskFilter` listed as rejecting due-field/entity/clearing input (only `TaskCreate`/`TaskUpdate` do); :118 "The module performs no I/O" (means `schemas.py`); :162 idempotency key "missing" (code rejects empty, `public.py:412`).

Reading: W count is flat (8 → 8) but the mix changed. The events cluster (4 W) and the fence-raise W are gone. Two slice3 W remain unchanged in substance (UI permission, `last_seen_at`) and one keeps its exact words (`create_task_in_uow`). New W: `GoalService` came back (old #2), one invented condition, one over-generalised outcome list, and two caller/callee attribution errors. V rose (19 → 23), again mostly meta and near-duplicates.

## Task 3: removal check (slice3 → slice4, five pages)

True and useful slice3 statements with no counterpart in any slice4 page (grep across all 15 pages). "Removal signs" = Sources lines or table citations in slice4 that no remaining sentence or row covers.

| # | slice3 page:line | Lost statement (verified true) | Verdict |
|---|---|---|---|
| L1 | architecture.md:187 | `list_tasks` fetches `limit + 1` rows to detect a next page; DST days can be 23 or 25 hours (`tasks/public.py:749-761`) | model wording (arch:176 shortened, no fragment) |
| L2 | architecture.md:199 | `get_demo_owner_id` selects `Owner` id 1 and raises `RuntimeError` before setup (`auth/public.py:159-164`) | model wording |
| L3 | architecture.md:221 | lock order: goal locks, then task row, then sorted entity-owner fences (`tasks/public.py:622`) | model wording |
| L4 | architecture.md:173 | `revalidate_account_session` checks token hash, owner, expiry and active identity in a short transaction (`auth/public.py:129-156`) | model wording (name only left, core-auth:161) |
| L5 | core-auth.md:30, :38 | login verifies credentials (`_login_verify`), locks the owner row, then issues session and CSRF state | model wording |
| L6 | core-auth.md:59 | Google invitation enrollment via `_google_invitation_branch` | model wording |
| L7 | core-auth.md:91 | `authenticated_session_ref` result is passed to `lock_access_fence(auth_sessions=(ref,))` before workspace/resource locks | model wording (paragraph intact) |
| L8 | core-auth.md:128 | `_authorize_owner_write` / `require_account_write` reject bad CSRF with 403 and header `X-CSRF-Error: invalid` (`dependencies.py:183-185, 213-217`) | probable code-side removal: `component--core-auth.md:203` cites `dependencies.py:210-217` but no sentence covers it |
| L9 | core-auth.md:158 | `public.py` locks the owner row for admission/lifecycle and locks session lookups before revalidation | model wording |
| L10 | core-auth.md:162 | rate-limit counters are Redis minute buckets with 120 s expiry; Redis outage fails closed with 503 (`routes.py:148-173`) | model wording |
| L11 | core-auth.md:192 | `account_id_for_email` applies the same normalization (`auth/public.py:283-287`) | model wording |
| L12 | modules-tasks.md:110 | web `Task` type has no `workspace_id`/`deleted_at` (`types.ts:9-23`) | model wording (generic sentence left at :115) |
| L13 | modules-tasks.md:126 | `export_page` and `validate_export_fences` read tasks directly from the table | probable code-side removal: `component--modules-tasks.md:146-150` three orphan Sources lines (`public.py:176-183`, `:245-252`, `tools.py:45`); page had 1 meta-line removal |
| L14 | modules-tasks.md:130 | `ensure_demo_tasks` returns created/existing counts (`seed.py:106-150`) | model wording |
| L15 | modules-tasks.md:164 | linked-task validation rejects a set that does not match stored rows (`tasks/public.py:942-945`) | model wording |
| L16 | modules-goals.md (data table) | reconcile writes `goal.milestones`/`goal.progress` on the loaded row; locked reads via `session.scalars` | probable code-side removal: `component--modules-goals.md:105` and `:116` still cite `public.py:535-537` and `:436-447`; the table at `:107-114` lost exactly those two rows |
| L17 | modules-goals.md (error handling) | `GoalExportPage` caps `items`/`fences` at 100 and `payload_bytes` at 16777216; `content_digest` pattern `^[0-9a-f]{64}$` (`goals/schemas.py:249-263`) | probable code-side removal: `component--modules-goals.md:152` cites `schemas.py:249-263` with no sentence for it |
| L18 | key_flows.md (entry points) | `AcceptPlanButton` opens `ConfirmAcceptDialog`; goal delete via `vm.remove.mutate`; `useTaskSaveMutation` sends the expected revision | model wording (section rewritten as a table; `vm.remove.mutate` exists literally, so the 3-segment rule keeps it) |
| L19 | key_flows.md (main flows) | `reconcile_task_milestone`: at most two goals, sets milestone `completed`, recomputes progress unless manual, bumps revision, raises `revision_exhausted` | model wording (only the two-goal bound survives, goals:150) |
| L20 | key_flows.md (error handling) | worker failure path: `safe_code` set, unknown → `cleanup_retry_required`, retry after one minute; returns `False` when the lock is not acquired (`deletion_worker.py:78-79, 127-153`) | model wording (diagram keeps only "retry on failure") |

Result: 20 lost true statements; 4 show code-side removal signs (L8, L13, L16, L17), 16 look like a different model write. None can be proven to be the identifier, meta or duplicate rule, because the pre-removal text is not stored. Checked the 3-segment rule against every 3+-segment name in the slice3 pages (`core.workspaces.admission.admit_scope`, `request.app.state.settings`, `vm.remove.mutate`, `lock_access_fence(...)`): all exist literally and would be kept; only `tasks.emit.task.*` (invented) would go.

Broken text left in slice4 (9 spots):
1. component--modules-tasks.md:146-150 — three Sources lines after the seeding paragraph, no sentence for them.
2. component--core-auth.md:203 — Sources line `dependencies.py:210-217` with no sentence.
3. component--core-auth.md:212-216 — one vague summary sentence carrying four Sources lines.
4. component--modules-goals.md:105/:116 — Sources cite `public.py:535-537`, `:436-447`; no row or sentence covers them.
5. component--modules-goals.md:152 — Sources cite `schemas.py:249-263`; no sentence covers them.
6. key_flows.md:54 — table row "Session management" with an empty Source cell.
7. key_flows.md:147 — a lone unsourced sentence closes the goals flow; no task flow section although Purpose (`:30`) promises one.
8. key_flows.md:84 — garbled "the create step is repeated in the owner-create effect".
9. architecture.md:104 — heading-residue sentence "Endpoints: the HTTP endpoints this repository provides, grouped by resource."
Formatting only (not counted): component--modules-tasks.md:113-141 puts one Sources line per sentence, separated by blank lines, after the paragraph.

## Task 4: scan of all 15 slice4 pages

Meta sentences that passed the filter:
- architecture.md:25 "This page describes…", "The text does not name a formal architectural pattern."
- architecture.md:29 "The component diagram on this page shows how these parts call each other."; :47 "The component diagram that shows these calls is already on the page, so it is not repeated here."
- component--core-auth.md:33 "This page describes the package's responsibilities…"; :84 "defines no key symbols"; :98 "Each row names the handler…"
- component--apps-web-modules-goals.md:77 "It does not describe any events… Those interfaces are not documented here."
- component--apps-web-modules-tasks.md:80 "The context also does not list events emitted by this component…"
- configuration.md:22 "…It does not describe the…"
- key_flows.md:32 and :43 "the context reports 317 more generated rows, so … not exhaustive".
- overview.md:22 "This page covers the repository layout…"
- Wiki description (final-status): "The text does not state the purpose of apps/web directly."
Why they pass: the regex lacks "context reports", "context also does not", "The text does not", "It does not describe"; the "no key symbols" rule skips sentences with a code span.

Backtick identifiers not in the repository (scripted grep over all tracked files; false hits such as bare file names, `Class.field` notation and regex fragments removed):
- `goals.enabled` (architecture.md:221, configuration.md:41, overview.md:66), `goals.erasure_order` (configuration.md:42, overview.md:67), `tasks.id` (configuration.md:44, overview.md:68), `tasks.version` (configuration.md:45, overview.md:69) — module-id-prefixed descriptor fields. They pass the 2-segment rule because each segment is a repository word.
- `apps/web/modules/tasks` (component--modules-tasks.md:25) — no such directory (real: `apps/web/src/modules/tasks`); the same label is in page titles and the architecture diagram nodes.
- No 3+-segment invented names found.

Mermaid edges that are not real dependencies:
- key_flows.md:134 `C->>S: Poll status by receipt` (web client → `deletion_service`): the client calls the status route (`deletion-api.ts:18`), never the service.
- key_flows.md:193-196 `B[PostgreSQL checkpoint phase] --> C[Auxiliary erasure]` and `C --> D[finalize_account_erasure]`: the checkpoint page is inside the auxiliary stage, and between auxiliary and finalize run remote, graph, storage, shared, database, references and verify (`deletion_cleanup.py:201-239`).
- overview.md:115 `D[Recover sweep every 30 s] --> C[Poll deletion status]`: the sweep drives erasure, not the client's polling.
- architecture.md:51-69, component--core-auth.md:129-138 and :173-182, key_flows.md:69, overview.md:35: all edges real.

Other wrong statements seen outside the three audited pages (not counted): key_flows.md:92 `last_seen_at` on each request; key_flows.md:122 "then deletes the `Owner`" (contradicts :205); key_flows.md:219 `create_task_in_uow` reconciles and export paths validate fences before returning; component--modules-goals.md:103 `GoalService`.

## Totals and verdict

Totals (three pages): slice3 398: 370 C (93.0%) / 8 W (2.0%) / 1 U (0.3%) / 19 V (4.8%); slice4 395: 363 C (91.9%) / 8 W (2.0%) / 1 U (0.3%) / 23 V (5.8%).

Remaining W by cause (8):

| Cause | Count | Items |
|---|---|---|
| Caller/callee attribution (a function credited with work its caller or a sibling does) | 3 | tasks:56, tasks:57, tasks:128 |
| Reversed UI guard polarity (`isAdminViewer`) | 1 | arch:201 |
| Conditional write stated as unconditional | 1 | core-auth:161 |
| Facade with no production caller presented as the write path | 1 | arch:173 |
| Invented gating condition | 1 | arch:212 |
| Over-generalised outcome list | 1 | core-auth:221 |

Could a code check fix them without a model?
- Yes, with the call graph the generator already has (503 edges): tasks:128 (no `list_tasks → _task_goal_locator` edge), tasks:56 (no `export_page → validate_export_fences` edge), arch:173 (`GoalService` has no non-test caller), and tasks:57 if "reconciles" is tied to `reconcile_*` callees (no `create_task_in_uow → reconcile_task_milestone` edge). That is 3-4 of 8.
- Yes, at fact level: arch:201 if the guard facts carried polarity ("disabled when `isAdminViewer`") instead of a bare subject; core-auth:161 if write facts carried their enclosing `if` condition.
- No: arch:212 and core-auth:221 need a model.
- Code also fixes all non-W leftovers found: extend the meta regexes (list above); make the 2-segment rule require the dotted pair to occur literally or be `Class.member` of a real class; drop or reattach Sources lines whose sentence was removed; flag empty table cells.

## What could not be checked

- Pre-removal page text is not stored, so removal attribution in Task 3 is by trace (orphan citations), not proof.
- Rendered UI and runtime behaviour were not observed.
- Only the three pages in Task 2 were read in full; the other twelve were scanned for Task 4 only.
- Unit counts are by hand, about ±5%.
