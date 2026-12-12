# Business Rules: Dashboard and gadget management

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-DASH-01 | Days has a value limit [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) | validation | api |  |
| BR-DASH-02 | Items may contain between 1 and 25 items [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) | validation | api |  |
| BR-DASH-03 | Matched keywords may contain at most 16 items [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) | validation | api |  |
| BR-DASH-04 | Reason must be between 1 and 300 characters long [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503) | validation | api |  |
| BR-DASH-05 | Rules may contain at least 1 items [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810) | validation | api |  |
| BR-DASH-06 | Source item ids may contain at most 100 items [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814) | validation | api |  |
| BR-DASH-07 | Rejected with "Too many previews" when the count is greater than the preview limit per minute [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415) | validation | — |  |
| BR-DASH-08 | Rejected with "source_ids must contain distinct values" when the source identifiers list contains duplicate entries [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820) | validation | — |  |
| BR-DASH-09 | Rejected with "Dashboard not found" when the dashboard lookup by dashboard ID returns a missing result [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154) | validation | — |  |
| BR-DASH-10 | Rejected with "Definition not found" when the gadget definition lookup by definition ID or the gadget definition usage lookup returns a missing result [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523) | validation | — |  |
| BR-DASH-11 | Rejected with "Dashboard not found" when the rows are None [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219) | validation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-DASH-01 | `days (range)` [dashboard/schemas.py:811-811](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L811-L811) |
| BR-DASH-02 | `items (max_length)` [dashboard/schemas.py:401-401](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L401-L401) [memory/schemas.py:273-273](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/memory/schemas.py#L273-L273) [news/topics.py:308-308](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/news/topics.py#L308-L308) |
| BR-DASH-03 | `DashboardHighlightRead.matched_keywords (max_length)` [dashboard/schemas.py:500-500](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L500-L500) |
| BR-DASH-04 | `DashboardHighlightRead.reason (max_length)` [dashboard/schemas.py:503-503](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L503-L503) |
| BR-DASH-05 | `rules (min_length)` [dashboard/schemas.py:810-810](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L810-L810) |
| BR-DASH-06 | `GadgetScope.source_item_ids (max_length)`, `source_item_ids (max_length)` [dashboard/schemas.py:86-86](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L86-L86) [dashboard/schemas.py:812-814](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L812-L814) |
| BR-DASH-07 | `guard:preview_rate_limited` [dashboard/routes.py:410-415](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L410-L415) |
| BR-DASH-08 | `GadgetDefinitionCreate.ensure_valid_source_ids`, `HighlightPreviewRequest.ensure_distinct.guard` [dashboard/schemas.py:294-295](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L294-L295) [dashboard/schemas.py:819-820](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/schemas.py#L819-L820) |
| BR-DASH-09 | `get_dashboard.result_is_none` [dashboard/routes.py:150-154](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L150-L154) |
| BR-DASH-10 | `definition_usage not found guard`, `get_definition not found guard` [dashboard/routes.py:495-499](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L495-L499) [dashboard/routes.py:519-523](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L519-L523) |
| BR-DASH-11 | `list_groups.rows_is_none` [dashboard/routes.py:215-219](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/dashboard/routes.py#L215-L219) |
