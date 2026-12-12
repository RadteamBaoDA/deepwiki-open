# Business Rules: Dashboard and gadget configuration

## Rules

| Class | Rules |
|---|---|
| validation | 12 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-DASH-01 | Days has a value limit [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) | validation | api |  |
| BR-DASH-02 | Items may contain at most 100 items [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) | validation | api |  |
| BR-DASH-03 | Dashboard highlight matched keywords may contain at most 16 items [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) | validation | api |  |
| BR-DASH-04 | Invalid task materialization idempotency scope [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412) | validation | api, domain |  |
| BR-DASH-05 | Dashboard highlight reason must be at most 1000 characters long [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503) | validation | api |  |
| BR-DASH-06 | Rules may contain at least 1 items [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810) | validation | api |  |
| BR-DASH-07 | Gadget scope source item ids may contain at most 100 items [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814) | validation | api |  |
| BR-DASH-08 | Rejected with "Too many previews" when the preview count for the minute exceeds the per-minute preview limit [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415) | validation | — |  |
| BR-DASH-09 | Rejected with "source_ids must contain distinct values" when the source IDs contain duplicate values [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820) | validation | — |  |
| BR-DASH-10 | Rejected with "Dashboard not found" when no dashboard is found for the requested dashboard ID [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154) | validation | — |  |
| BR-DASH-11 | Rejected with "Definition not found" when no gadget definition is found for the requested definition ID [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523) | validation | — |  |
| BR-DASH-12 | Rejected with "Dashboard not found" when the dashboard is not found [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-DASH-01 | `days (range)` [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) |
| BR-DASH-02 | `items (max_length)` [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) [news/topics.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L308-L308) |
| BR-DASH-03 | `DashboardHighlightRead.matched_keywords (max_length)` [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) |
| BR-DASH-04 | `position (range)` [dashboard/schemas.py:346-346](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L346-L346) [tasks/public.py:412-412](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/tasks/public.py#L412-L412) |
| BR-DASH-05 | `DashboardHighlightRead.reason (max_length)` [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503) |
| BR-DASH-06 | `rules (min_length)` [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810) |
| BR-DASH-07 | `GadgetScope.source_item_ids (max_length)`, `source_item_ids (max_length)` [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814) |
| BR-DASH-08 | `guard:preview_rate_limited` [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415) |
| BR-DASH-09 | `GadgetDefinitionCreate.ensure_valid_source_ids`, `HighlightPreviewRequest.ensure_distinct.guard` [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820) |
| BR-DASH-10 | `get_dashboard.result_is_none` [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154) |
| BR-DASH-11 | `definition_usage not found guard`, `get_definition not found guard` [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523) |
| BR-DASH-12 | `list_groups.rows_is_none` [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219) |
