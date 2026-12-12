# Business Rules: Upload and ingest source documents

## Rules

| Class | Rules |
|---|---|
| validation | 5 |
| state | 2 |

| Id | Statement | Class | Enforced at | Flag |
|---|---|---|---|---|
| BR-ING-01 | Rejected with "Chat attachment not found" when there is no document, or the document's source is not a chat attachments source within the given scope and workspace mode [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610) | validation | — |  |
| BR-ING-02 | Rejected with "Managed collector grants rotate during connector activation" when the connector does not allow external collector credential issuance for the source in the given scope [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103) | validation | — |  |
| BR-ING-03 | The condition of this rule could not be worded in business terms. [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112) | validation | — |  |
| BR-ING-04 | Rejected with "Ingestion run not found" when no ingestion run is found for the requested run ID [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180) | validation | — |  |
| BR-ING-05 | Rejected with "Ingestion run not found" when the ingestion run is not found [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251) | validation | — |  |
| BR-ING-06 | PickSession can change from picked to consumed. [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115) | state | — |  |
| BR-ING-07 | PickSession can change from waiting to scanned. [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91) | state | — |  |

## Traceability

| Rule | Code |
|---|---|
| BR-ING-01 | `chat attachment not found` [ingestion/routes.py:604-610](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L604-L610) |
| BR-ING-02 | `collector_credential_admission` [ingestion/routes.py:95-103](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L95-L103) |
| BR-ING-03 | `pick.guard.poll_expired` Condition: `not doc or doc.get("expires_at", 0) <= time.time()` [pick/public.py:111-112](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L111-L112) |
| BR-ING-04 | `run_not_found` [ingestion/routes.py:179-180](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L179-L180) |
| BR-ING-05 | `retry_run_not_found` [ingestion/routes.py:250-251](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/ingestion/routes.py#L250-L251) |
| BR-ING-06 | `pick.state.picked_to_consumed` [pick/public.py:115-115](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L115-L115) |
| BR-ING-07 | `pick.state.waiting_to_scanned` [pick/public.py:91-91](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/pick/public.py#L91-L91) |
