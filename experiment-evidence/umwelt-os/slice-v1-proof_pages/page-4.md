# Goals and Milestones

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [modules/goals/models.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/models.py)
- [modules/goals/schemas.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/schemas.py)
- [modules/goals/routes.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/routes.py)
- [modules/goals/seed.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/seed.py)
- [apps/web/src/modules/goals/goal-detail.tsx](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-detail.tsx)
- [apps/web/src/modules/goals/goal-progress-bar.ts](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-progress-bar.ts)
</details>

# Goals and Milestones

The Goals and Milestones feature lets users track goals, each with a revision, milestones, and optional linked tasks. Goal mutations are exposed to agents as registered tools, and write operations are gated behind explicit owner approval. Goal plans can also be materialized into tasks and milestones, and active goals are surfaced on the dashboard and in the web goal list.

This page covers the tool surface, the approval gate, plan materialization, the dashboard widget, and the list UI. The provided context does not include the goal models, schemas, routes, seed data, goal detail view, or progress bar, so those components are not described here.

## Agent Goal Tools

The goals module registers `goals.create`, `goals.update`, and `goals.delete` as tools. Each write tool is marked `write=True`, and its description requires explicit owner approval. Updates and deletes must name the expected revision, which provides optimistic concurrency control.

| Tool | Required Arguments | Optional Arguments | Write |
|---|---|---|---|
| `goals.create` | `title` | Goal fields (`_GOAL_FIELDS`) | Yes |
| `goals.update` | `goal_id`, `expected_revision` | Goal fields (`_GOAL_FIELDS`) | Yes |
| `goals.delete` | `goal_id`, `expected_revision` | None | Yes |

All three schemas set `additionalProperties: False`, so unknown keys are rejected. `goal_id` uses the `_UUID` schema, and `expected_revision` uses the `_REVISION` schema.

```python
add(
    "goals.update",
    "Update one goal at its expected revision after explicit owner approval.",
    {
        "type": "object",
        "required": ["goal_id", "expected_revision"],
        "additionalProperties": False,
        "properties": {"goal_id": _UUID, "expected_revision": _REVISION, **_GOAL_FIELDS},
    },
    _writer(_update),
    write=True,
)
```

Sources: [modules/goals/tools.py:217-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L217-L251), [modules/goals/tools.py:243-254](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L243-L254)

## Owner Approval Gate

Write tools are wrapped by `_writer(...)`, and their descriptions state that they execute only after explicit owner approval. The approvals module stores pending approval rows that bind the tool name, version, schema fingerprint, arguments, argument hash, destination, and source fences. A row is created with `status="pending"` and an expiry derived from `expiry_hours`. If an existing row no longer matches the tool identity or schema, the code treats the request as changed.

```mermaid
sequenceDiagram
    autonumber
    participant Agent
    participant Registry as Tool Registry
    participant Approvals as Approval Row
    participant Owner
    participant Writer as Goal Writer
    Agent->>Registry: Call goals.update
    Registry->>Approvals: Create pending row
    Note over Approvals: Binds args, hash, schema
    Owner->>Approvals: Approve request
    Approvals->>Writer: Execute with expected revision
    Writer-->>Agent: Updated goal result
```

Sources: [modules/agents/approvals.py:112-135](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/agents/approvals.py#L112-L135), [modules/goals/tools.py:217-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/tools.py#L217-L251)

## Plan Materialization into Tasks and Milestones

`_create_plan_tasks_and_milestones` turns a `PlanProposal` into real records on a goal. The function works on a goal row that is already locked by the caller. It creates each proposal task in order through `tasks.create_task_in_uow`, and it appends milestones built from a deep copy of the goal's existing milestones. Each milestone links to its created task by `task_index`. A milestone starts in the completed state only when its linked task is already `done`.

The operation is idempotent per `(goal, proposal_id, index)`, according to the docstring. Before creating anything, the code checks for milestone ID collisions and raises `GoalConflict("milestone_id_conflict", ...)` when a proposal milestone ID already exists on the goal.

```mermaid
graph TD
    A[Locked goal row] --> B[Copy existing milestones]
    B --> C[Create tasks in order]
    C --> D[Build milestones by task_index]
    D --> E{Linked task done?}
    E -->|Yes| F[Milestone completed]
    E -->|No| G[Milestone pending]
```

Sources: [modules/goals/public.py:934-971](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/goals/public.py#L934-L971)

## Dashboard Active Goals Widget

The dashboard builds a `goals` widget by calling `goals.list_goals` with `GoalFilter(status="active", limit=MAX_ITEMS)`. The widget's status is `"ok"` when items exist and `"empty"` otherwise. Its `updated_at` is the maximum item `updated_at`. Because goals are not date-scoped, the widget sets `source_status="active_goals"` to indicate that. Each item exposes `id`, `title`, and `progress`.

Sources: [modules/dashboard/context.py:83-117](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/context.py#L83-L117)

## Goal List UI

The web goal list renders goals as `GoalCard` components inside a responsive grid (`grid-cols-1 md:grid-cols-2`) and passes an `onSelectGoal` callback to each card. Paging is handled by `GoalPager`, which receives `showPageInfo` and `showNext` flags. These flags are hidden when `boundedIds` is non-empty. Next-page loading calls `loadNextOwnerPage`, and previous-page navigation updates the active page index.

Sources: [apps/web/src/modules/goals/goal-list.tsx:226-244](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/goals/goal-list.tsx#L226-L244)

## Summary

Goals are managed through approval-gated agent tools that enforce revision checks, and plans can be materialized into ordered tasks and milestones with conflict detection and idempotency. Active goals feed the dashboard, and the web list provides paginated browsing. The approval layer ensures that agent-initiated writes require explicit owner consent before execution.