# Accuracy audit — developer wiki, v2 engine vs original engine (Umwelt-OS)

Source of truth: `RadteamBaoDA/Umwelt-OS` at `31d120c` (local clone `C:/Users/doana/.adalflow/repo/RadteamBaoDA_Umwelt-OS`).
v2 pages: `slice2-design_pages/` (index pages skipped). Original-engine (v1) pages: `slice-v1-proof_pages/`.
Audit date: 2026-12-10. Read-only; no `.env` read; no page or repo modified.

## 1. Method

- **Unit** = one prose sentence, one table data row, or one Mermaid edge/message. Headings, code blocks and `Sources:` lines are not units. Unit counts come from a script over each page (sentence split on `.?!`, table rows minus separators/headers, mermaid lines with arrows), so they are approximate (±5%).
- **Verdict** per unit: CORRECT (source says it), WRONG (source contradicts it), UNSUPPORTED (no source says it; includes "AI-proposed", which `modules/goals/tools.py:1-4` contradicts by omission), VAGUE (true-ish but ambiguous, meta-text about the page itself, or misattributed). Every non-CORRECT verdict below was checked against source lines; CORRECT is the remainder after the full read of each page plus source spot checks of every table, diagram and constant.
- **Citation** per `Sources:` block: OK (specific range, ≤~150 lines, holds the evidence), NEAR (right file but shifted/whole-file range, broken URL, or multi-line stack), WRONG (cited lines do not support the claim), NONE (missing or truncated). Blocks attached to non-CORRECT units were each checked; the rest were sampled, so citation counts are estimates (marked ~).
- **Diagrams**: every edge checked (imports via grep on `from modules.X` / `@/modules/X`, calls via reading the caller).

### v1 pages chosen (6)

| v1 page | Title | Comparable v2 page | On-subject? |
|---|---|---|---|
| page-1 | Project Overview | overview.md | No: covers sources/connectors/chat/dashboard; nothing on tasks, goals or auth |
| page-2 | Architecture Overview | architecture.md | No: header lists tasks/goals/auth `public.py`, body covers sources/connectors/ingestion/chat |
| page-4 | Goals and Milestones | component--modules-goals.md | Yes (tools, approval gate, plan materialisation, dashboard widget, list UI); says models/schemas/routes not in context |
| page-5 | Tasks and Due Dates | component--modules-tasks.md | Partly (GET /tasks, tools, `task_due` automation, rule editor); says models/schemas not in context |
| page-7 | Frontend Modules and Components | component--apps-web-modules-tasks.md | No: entities route, global settings, MCP details, upload progress; no tasks web module |
| page-8 | Authentication and Session Management | component--core-auth.md | Partly (session list/revoke, Google callback); also agents/OAuth connectors |

v1 has no key-flows page; page-9 (Account Deletion Workflow) was not audited.

## 2. Totals

### v2 (7 pages)

| Page | Units | C | W | U | V | Cit. blocks | OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|---|
| overview.md | 106 | 97 | 3 | 2 | 4 | 8 | ~6 | ~2 | 0 | 0 |
| architecture.md | 149 | 137 | 8 | 0 | 4 | 29 | ~23 | ~3 | ~3 | 0 |
| key_flows.md | 141 | 129 | 4 | 1 | 7 | 38 | ~30 | ~4 | ~3 | 1 |
| component--modules-tasks.md | 103 | 96 | 4 | 2 | 1 | 47 | ~36 | ~8 | ~3 | 0 |
| component--modules-goals.md | 81 | 79 | 0 | 1 | 1 | 19 | ~18 | ~1 | 0 | 0 |
| component--core-auth.md | 137 | 129 | 7 | 0 | 1 | 45 | ~37 | ~5 | ~3 | 0 |
| component--apps-web-modules-tasks.md | 57 | 55 | 1 | 0 | 1 | 9 | ~8 | ~1 | 0 | 0 |
| **Total** | **774** | **722 (93.3%)** | **27 (3.5%)** | **6 (0.8%)** | **19 (2.5%)** | **195** | **~158** | **~24** | **~12** | **1** |

### v1 (6 pages)

| Page | Units | On-subject units | C | W | U | V | Cit. blocks | OK | NEAR | WRONG | NONE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| page-1 | 91 | 0 | 88 | 0 | 1 | 2 | 18 | 18 | 0 | 0 | 0 |
| page-2 | 58 | 0 | 55 | 0 | 1 | 2 | 18 | 18 | 0 | 0 | 0 |
| page-4 | 47 | 47 | 43 | 0 | 0 | 4 | 5 | 5 | 0 | 0 | 0 |
| page-5 | 53 | ~35 | 50 | 0 | 0 | 3 | 7 | 3 | 4 | 0 | 0 |
| page-7 | 69 | 0 | 68 | 0 | 0 | 1 | 12 | 7 | 5 | 0 | 0 |
| page-8 | 69 | ~40 | 65 | 0 | 0 | 4 | 12 | 12 | 0 | 0 | 0 |
| **Total** | **387** | **~122** | **369 (95.3%)** | **0** | **2 (0.5%)** | **16 (4.1%)** | **72** | **63** | **9** | **0** | **0** |

Reading the two tables together: v1 is more precise (0 WRONG) but only ~122 of its 387 units are about the audited subjects (tasks, goals, auth, task web module); half its pages describe other modules under misleading titles. v2 makes ~722 correct on-subject statements against v1's ~113, at the cost of 27 WRONG ones.

## 3. Ten most damaging WRONG statements in v2

| # | Page:line | Statement (verbatim or exact excerpt) | Contradicting source (31d120c) |
|---|---|---|---|
| 1 | architecture.md (component diagram) | Web edges `account -->|4| goals`, `goals -->|3| account`, `tasks -->|1| account`, `tasks -->|2| goals` | The only cross-module web import is `apps/web/src/modules/goals/types.ts:3` → `@/modules/tasks` (goals→tasks), which the diagram omits. All four drawn web edges are invented. |
| 2 | architecture.md:157 | "Goal operations run through the `GoalService` facade over an async SQLAlchemy session." | `modules/goals/routes.py:62-166` call module-level functions in `goals/public.py`; `GoalService` (`public.py:1126`) is used only by tests. |
| 3 | component--modules-tasks.md:50 | "`create_task_in_uow` creates tasks and reconciles them with goals." | `modules/tasks/public.py:390-445` adds and flushes only. Reconcile (`reconcile_task_milestone`) is called by `create_task` at 465-474, so plan-accepted tasks are not reconciled by this function. |
| 4 | architecture.md:198 | "The task completion checkbox is shown to the administrator viewer, while the edit form and the delete dialog are gated for non-admin viewers." | `apps/web/src/modules/tasks/task-list.tsx:184` disables the checkbox for admin viewers; `task-detail.tsx:357` and `:405` hide edit form and delete dialog *for* admin viewers. Reversed. |
| 5 | component--core-auth.md:136; key_flows.md:131 | "the CSRF endpoint updates `csrf_hash`" / "CSRF validation reads the stored `csrf_hash` and updates it when the session row changes." | `core/auth/routes.py:286-291` (`GET /csrf`) writes no row; `_valid_csrf` (`dependencies.py:63-77`) only reads. `csrf_hash` is rotated in `GET /session`, `routes.py:1178-1181`. |
| 6 | key_flows.md:131 (also core-auth.md:136) | "Each request reads the session row and updates `last_seen_at`." | `core/auth/dependencies.py:124-132`: touched only when `session_idle_hours` is set and more than `_LAST_SEEN_TOUCH_SECONDS` (300 s, line 22) have passed. |
| 7 | component--core-auth.md:102 | Dependency diagram edge `R[routes.py] --> D2[require_owner]` | `core/auth/routes.py` never references `require_owner`; its write routes use `require_account_write` (e.g. 1240, 1260), and that edge — plus `deletion_routes → require_account_write` (`deletion_routes.py:84-133`) — is missing. |
| 8 | core-auth.md:187, :209; key_flows.md:89; overview.md:132 | Identifiers `auth_session_invalid`, `account_deletion.invariant_account_workspace`, `account_deletion.lock_connection_changed`, `account_deletion.checkpoint_changed`, `read_deletion_operation_by_receipt`, `read_by_id`, job `account_deletion.recover_sweep` | None exist. Code raises plain `HTTPException`/`RuntimeError` messages; receipt lookup is `receipt_operation` (`core/auth/deletion_service.py:42-49`); worker uses `session.get`; job is `CronSpec(recover_account_deletions, 30, run_at_startup=True)` at `apps/worker/main.py:529`. A developer grepping these names finds nothing. |
| 9 | component--modules-tasks.md:146 | "Locator checks in `delete_task` reject a task that is absent or no longer linked to the given goal." | `modules/tasks/public.py:776-853` has no goal-link check (sets `deleted_at` 831, bumps `revision` 832). The goal-link-moved check exists only on update (`_require_update_revision`, 548-566). |
| 10 | architecture.md:153, :161 | "The model holds progress, status, milestones, and accepted proposals in JSONB fields" / "Paginated export snapshots are stored with content digests." | `modules/goals/models.py:30-112`: `progress` is Float, `status` String. `export_page` (`goals/public.py:161-279`) computes digests per page; nothing is stored. |

Other WRONG v2 statements (lower impact): overview diagram edges `PUB --> core/auth public.py` (overview.md:44) and `JOB[deletion_worker] --> AUTH` (:47) — facades and worker do not import `core/auth/public.py`; component--modules-tasks.md:125 "`entity_ids` are not stored as task-owned data" (JSONB column, `tasks/models.py:98`); component--modules-tasks.md:158 "Linked-task validation ... rejects batches containing a task at `MAX_REVISION`" (that check is in `detach_goal_tasks`, `public.py:990-991`); core-auth.md:139 "Google login and link branches read the identity by `scalar` before deciding which path to take" (path comes from state `purpose`, `routes.py:1078-1095`); web-tasks.md:76 "Every write carries an `expected_revision`" (create does not).

UNSUPPORTED in v2: "AI-proposed" plans (overview ×2, goals ×1; `goals/tools.py:1-4` says plan proposals are not a tool), "task-related messaging" / "publishes three task lifecycle events" (events are only declared in `tasks/descriptor.py:25`; every write calls `commit_with_replay(session, [], ...)`), "External task messaging events" (key_flows).

VAGUE in v2 (main ones): meta-text ("call graph appears in the component_diagram already on this page", "`table:http_endpoints` table already on this page"); overview Build/Run section saying it cannot document anything; host-only bootstrap recovery (`core/auth/recovery.py`) placed under account deletion; `_raise_if_owner_lock_busy` "handles the database error" (it raises 409); truncated text at key_flows.md:73 ("useTaskSaveMutation,") and a truncated Sources line at key_flows.md:143; one WRONG citation (logout cited at `routes.py:991`, real 1186-1200).

## 4. v1 findings

- **No WRONG statements found.** Every spot-checked claim held: sources export bounds and fingerprint (`sources/_export.py:158-205`), purge guard (`sources/worker.py:648-676`), GitHub tool fences (`tools/builtins.py:405-436`), lock order docstring (`github_hints.py:1155-1201`), RSS 409 / 65 s timeout (`connectors/routes.py:1296-1324`), batches of 32 (`dashboard/_reads.py:175-203`), goals/tasks tool registration and risk/size limits (`goals/tools.py:155-253`, `tasks/tools.py:150-234`), approval row binding (`agents/approvals.py:105-140`), `_create_plan_tasks_and_milestones` behaviour (`goals/public.py:942-1005`), `GET /tasks` query contract incl. default timezone `Asia/Ho_Chi_Minh` and `_no_store` (`tasks/routes.py:63-100`), `task_due` producer (`automations/producers.py:280-310`), rule editor bounds, session list/revoke rules (`core/auth/routes.py:1203-1275`), Google callback recheck (`routes.py:1078-1112`), enrollment 401 (`core/workspaces/routes.py:487-501`), e2e logout test.
- All 12 + 8 + 5 + 5 + 6 + 3 diagram edges checked are CORRECT (import direction confirmed by grep for page-1/page-2 module diagrams).
- VAGUE: meta-text admitting that listed files (models, schemas, routes) were "not in the provided context" while the page header lists them (page-4, page-5); three pages end in an empty `## Summary` (page-2, page-5, page-8); page-8 "The API never exposes the token hash directly" (it returns the 16-char hash prefix, `routes.py:1203-1205`); revoke-one flowchart omits 404 on zero rows; page-8 attributes workspace password enrollment to `core/auth/routes.py`; page-4 approval sequence edges `Registry->>Approvals` and `Approvals->>Writer` simplify `run_approved_write`.
- Citations: no WRONG. NEAR = `tasks/routes.py:52-92` cited four times (list route is 63-115, `_call` 39-60) and five blocks under `apps/web/src/app/(workspace)/...` with an empty URL `()`.
- Structural defect: page-1, page-2 and page-7 do not cover the subject their title and header promise. The "Relevant source files" header (tasks/goals/auth) does not match the body citations (sources/connectors/chat).

## 5. Coverage gaps

| Topic | v2 | v1 |
|---|---|---|
| Routes | Full: task (5), goal (6), auth (18), account-deletion routes with methods, deps and status codes. | Only `GET /tasks` (full query contract), 3 session routes, Google callback. No goal routes, no task write routes, no login/CSRF/logout routes. |
| Authorization layer | Partial. Names `require_workspace_observer_read` / `require_workspace_write`, `admit_scope`, `require_account(_write)`, CSRF. Misses `module_dependency("tasks"/"goals")` gating on every router; does not show that workspace guards call `core.auth` deps; core-auth diagram wrong (#7). | Tool permissions (`tasks.write`/`goals.write`), owner-approval gate, `require_account_write` on session revoke, admin gate in global settings. No HTTP-route authorization for tasks/goals at all. |
| Commit / transaction path | Partial. Lock order for `update_task` (admission → goals sorted → task FOR UPDATE → entity fences) described; `commit_with_replay` named but its role (outbox + replay as one ordered unit, `core/realtime/service.py:908`) and the empty replay list never explained; creates "publishing events" claimed instead. | None for tasks/goals. `commit_with_replay` appears only in an ingestion test. |
| Optimistic concurrency / revisions | Good. `expected_revision` bounds, `MAX_REVISION`, `stale_revision` / `revision_exhausted` 409 with `current_revision`, client conflict flow (409 → `getTask` → `conflictedTask`). | Only "tools require `expected_revision`". No 409 codes, no revision bump, no client handling. |
| Goal progress recalculation | Partial. Formula (`_calculate_progress`, completed/total×100, 1 dp) and `reconcile_task_milestone` mentioned; no key flow for task write → goal reconcile; misattributes reconcile to `create_task_in_uow` (#3); `_reconcile_goal` read-time projection only vaguely described. | None (only "milestone starts completed if task already done" at plan time). |
| Client data layer | Good for tasks web: React Query keys, invalidation, batches of 4 / 100-ID cap, 404 → missing, conflict UX, admin-viewer gating. Goals web and account web pages not in audited set; architecture.md gets the web dependency graph and admin gating wrong (#1, #4). | None for tasks/goals. Only upload progress, MCP details, settings gate. |
| Other | No task or goal flow in Key Flows (only auth/deletion); PostgreSQL never named; `require_active_goal_link`, view semantics (today/upcoming) and the `(status='done') = (completed_at IS NOT NULL)` constraint thin. | Half the pages off-subject; models, schemas, goal routes, progress, deletion all absent from the audited set. |

## 6. Judgement

- **Trust v1 for what it says; it says little about the subject.** Zero WRONG in 387 units, all citations usable, but ~70% of its units describe sources/connectors/chat/upload under titles that promise tasks, goals, auth and the frontend. A developer looking for task/goal/auth behaviour gets almost nothing.
- **Use v2 as the developer wiki, but not unverified.** It covers the subjects (routes, guards, revisions, client data layer, deletion pipeline) with ~6x more correct on-subject statements, and its tables (endpoint, permission, config, constants, guards) and the accept-plan / deletion diagrams are accurate. Its 27 WRONG units cluster in exactly the places a developer acts on: dependency diagrams, "which function does X", and invented identifiers.

### What v2 must fix first

1. **Diagram edges from real imports only.** Build module/component edges from the import graph (web `@/modules/X`, Python `from modules.X` / `core.X`) and drop any edge without an import; fixes #1, #7 and the overview PUB/JOB edges.
2. **No invented identifiers.** Reject any backticked symbol, error code or job name that does not occur in the repo (one grep per identifier at generation time); fixes #8 and the `recover_sweep` job name.
3. **Function-level attribution check.** For "function F does X" sentences, require the cited range to be inside F's body; fixes #3, #9, the `MAX_REVISION` misattribution and the CSRF/`last_seen_at` claims (#5, #6).
4. **Add the missing flows:** task create/update/delete → `reconcile_task_milestone` → goal revision bump; `module_dependency` + workspace guard → `core.auth` dependency chain; what `commit_with_replay` does with an empty replay list (and say that task/goal events are declared but not emitted).
5. **Generation hygiene:** remove meta-text about the page itself, fix truncated lines/Sources, and stop "AI-proposed" style inference.
