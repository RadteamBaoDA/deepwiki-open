# General functions

## What It Is For

The general functions area makes sure that information is checked before the system acts on it. [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612) Requests to list results must ask for between 1 and 1000 items, which keeps each response a manageable size. [events/replay.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L89-L90) Owner references must be positive numbers, so requests cannot point to accounts that do not exist. [events/replay.py:91-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L91-L92) An accepted source must have a generation number of at least 1. [documents/schemas.py:468-468](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/documents/schemas.py#L468-L468) Account email addresses must be valid email addresses. [auth/public.py:22-38](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/public.py#L22-L38) Account identifiers for the external hosting provider must be 32 hexadecimal characters. [auth/schemas.py:22-22](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/auth/schemas.py#L22-L22) Together, these rules protect data quality and restrict outbound requests, but the records provided do not describe every general function in full. [entities/_crud.py:93-96](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/knowledge/entities/_crud.py#L93-L96) [providers/media_movies_tv.py:612-612](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/modules/connectors/providers/media_movies_tv.py#L612-L612)

## Use Cases

| Id | Title | Kind | Actors |
|---|---|---|---|

## Rules

The business rules of this feature are listed in [Business Rules: General functions](fn-rules--cap-gen) [events/replay.py:89-90](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L89-L90) [events/replay.py:91-92](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/core/events/replay.py#L91-L92).

## Traceability

| Use case | Code |
|---|---|
