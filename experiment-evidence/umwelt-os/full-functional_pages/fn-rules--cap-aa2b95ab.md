# Business Rules: Knowledge document search, retrieval and sharing

## Rules

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-WORK-01 | Cursor must be at most 256 characters long [search/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L31-L31) | validation | api |  |
| BR-WORK-02 | Expected revision must be between 1 and 9007199254740991 [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237) | validation | api |  |
| BR-WORK-03 | Items shown must be between 1 and 100 [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) | validation | api |  |
| BR-WORK-04 | Number has a value limit [documents/routes.py:637-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L637-L637) | validation | api |  |
| BR-WORK-05 | Openlibrary_query_invalid [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27) [providers/openlibrary.py:97-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/openlibrary.py#L97-L98) | validation | api, domain, ui | Inconsistency |
| BR-WORK-06 | Search events must be between 1 and 1000 characters long [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27) | validation | api |  |
| BR-WORK-07 | Resource revision must be at least 1 [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238) | validation | api |  |
| BR-WORK-08 | Rejected with "Resource not found" when the document locks are not acquired for the shared resource under the given scope and multi-workspace mode [workspaces/public.py:819-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L819-L825) | validation | — |  |
| BR-WORK-09 | Rejected when an API error with status 409 and error code 'brief_evidence_not_shared' is returned [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45) | validation | — |  |
| BR-WORK-10 | Rejected with "invariant violated: unexpected type for workspace" when the workspace is not a workspace context [search/routes.py:192-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L192-L193) [search/routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L136-L137) | validation | — |  |
| BR-WORK-11 | Rejected with "Unknown storage backend" when a key error occurs while looking up the builder for the requested name during a workspace share view or search [storage/factory.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/storage/factory.py#L41-L42) | validation | — |  |
| BR-WORK-12 | Rejected with "Citation evidence is no longer available" when the retrieved chunks are missing or the first chunk belongs to a different document than the requested one [documents/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L682-L683) | validation | — |  |
| BR-WORK-13 | Rejected with "invariant violated: unexpected type for workspace" when the workspace is not a workspace context [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82) | validation | — |  |
| BR-WORK-14 | Rejected with "Document cleanup operation not found" when the operation is missing [documents/routes.py:538-539](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L538-L539) | validation | — |  |
| BR-WORK-15 | Rejected with "Search source fence exceeds its supported bound" when the source generation fences are not None and their count is greater than 100; states=None [search/public.py:1048-1049](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1048-L1049) | validation | — |  |
| BR-WORK-16 | Rejected with "Document version not found" when the version is None, while the state is None [documents/routes.py:654-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L654-L655) | validation | — |  |
| BR-WORK-17 | Rejected with "Document not found" when the versions value is None [documents/routes.py:625-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L625-L626) | validation | — |  |
| BR-WORK-18 | Rejected with "Search results changed; retry" [search/routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L60-L61) | validation | — |  |
| BR-WORK-19 | Viewing or searching workspace shares is a calculation step with no further detail defined. [documents/_translation.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_translation.py#L91-L91) [documents/routes.py:692-692](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L692-L692) | calculation | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-WORK-01 | `SearchRequest.cursor (max_length)` [search/schemas.py:31-31](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L31-L31) |
| BR-WORK-02 | `ShareUpsert.expected_revision (min)` [workspaces/schemas.py:237-237](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L237-L237) |
| BR-WORK-03 | `SearchRequest.limit (min)` [search/schemas.py:30-30](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L30-L30) |
| BR-WORK-04 | `number (range)` [documents/routes.py:637-637](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L637-L637) |
| BR-WORK-05 | `SearchRequest.query (max_length)`, `query (max_length)` [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27) [providers/openlibrary.py:97-98](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/openlibrary.py#L97-L98) [search/search-page.tsx:404-404](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/search/search-page.tsx#L404-L404) [chat/chat-source-picker.tsx:17-20](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/chat/chat-source-picker.tsx#L17-L20) [settings/openrouter-model-browser.tsx:533-533](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/openrouter-model-browser.tsx#L533-L533) |
| BR-WORK-06 | `SearchRequest.query (min_length)` [search/schemas.py:27-27](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/schemas.py#L27-L27) |
| BR-WORK-07 | `ShareUpsert.resource_revision (min)` [workspaces/schemas.py:238-238](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/schemas.py#L238-L238) |
| BR-WORK-08 | `rule.guard:_owner_visible_projection:819` [workspaces/public.py:819-825](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/workspaces/public.py#L819-L825) |
| BR-WORK-09 | `evidence-not-shared-409` [dashboard/brief-sharing.tsx:42-45](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/dashboard/brief-sharing.tsx#L42-L45) |
| BR-WORK-10 | `guard:workspace-type-invariant-search`, `guard:workspace-type-invariant-search-members` [search/routes.py:192-193](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L192-L193) [search/routes.py:136-137](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L136-L137) |
| BR-WORK-11 | `storage_backend.unknown_name` [storage/factory.py:41-42](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/storage/factory.py#L41-L42) |
| BR-WORK-12 | `guard:get_citation_target:chunk_mismatch` [documents/routes.py:682-683](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L682-L683) |
| BR-WORK-13 | `rule.guard:_member_fence:81` [search/routes.py:81-82](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L81-L82) |
| BR-WORK-14 | `guard:get_deletion_operation:operation_is_none` [documents/routes.py:538-539](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L538-L539) |
| BR-WORK-15 | `guard:source_fence_bound` [search/public.py:1048-1049](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/public.py#L1048-L1049) |
| BR-WORK-16 | `guard:get_version:version_is_none` [documents/routes.py:654-655](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L654-L655) |
| BR-WORK-17 | `guard:list_versions:versions_is_none` [documents/routes.py:625-626](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L625-L626) |
| BR-WORK-18 | `rule.guard:_gate_member_hits:60` [search/routes.py:60-61](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/search/routes.py#L60-L61) |
| BR-WORK-19 | `calc:excerpt`, `calculation:get_citation_target:excerpt` [documents/_translation.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/_translation.py#L91-L91) [documents/routes.py:692-692](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/routes.py#L692-L692) |
