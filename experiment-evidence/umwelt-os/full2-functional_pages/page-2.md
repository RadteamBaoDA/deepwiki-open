# Getting Started and Local Development

<details>
<summary>Relevant source files</summary>

The following files were used as context for generating this wiki page:

- [README.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/README.md)
- [package.json](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/package.json)
- [docker-compose.dev.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.dev.yml)
- [docker-compose.test.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/docker-compose.test.yml)
- [scripts/dev_workspace.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/dev_workspace.py)
- [scripts/ensure_env.py](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/scripts/ensure_env.py)
- [.github/workflows/ci.yml](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/.github/workflows/ci.yml)
- [AGENTS.md](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/AGENTS.md)
</details>

# Getting Started and Local Development

> **Note:** The provided source files do not include the files that normally document setup and local development (such as `README.md`, `package.json`, the Docker Compose files, `scripts/`, `.github/workflows/ci.yml`, or `AGENTS.md`). The content below is limited to what can be observed from the unit tests and the web settings entry point that were provided.

## Introduction

Umwelt-OS is split into a Python backend under `modules/` and a TypeScript web front end under `apps/web/`. The provided files show how the backend is organized into domain modules and how the unit tests mirror that structure. Setup commands, environment variables, and service dependencies are not present in the provided files, so they are not documented here.

## Observed Repository Layout

The provided files reference the following top-level areas:

| Area | Evidence in provided files |
|---|---|
| `modules/` | Domain packages such as `sources`, `connectors`, `tools`, `chat`, `ingestion`, `knowledge`, and `dashboard` |
| `tests/unit/modules/` | Unit tests that mirror the `modules/` package structure |
| `apps/web/src/modules/` | Front-end feature modules, including `sources`, `settings`, and `mcp` |

Sources: [tests/unit/modules/sources/test_schemas.py:185-215](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/sources/test_schemas.py#L185-L215), [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664), [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9)

```mermaid
graph TD
    A[Repository root] --> B[modules]
    A --> C[tests/unit/modules]
    A --> D[apps/web/src/modules]
    C -->|mirrors| B
    D -->|UI for| B
```

## Running Unit Tests

The unit tests are async-aware. Tests that exercise coroutines are marked with `@pytest.mark.asyncio`, which indicates pytest with the pytest-asyncio plugin. The tests use `AsyncMock` sessions and `unittest.mock.patch` to isolate module functions. The provided files do not show the exact test command or the plugin configuration.

Sources: [tests/unit/modules/connectors/test_provisioning.py:634-664](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/connectors/test_provisioning.py#L634-L664), [tests/unit/modules/ingestion/test_public.py:360-393](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/tests/unit/modules/ingestion/test_public.py#L360-L393)

## Front-End Entry Point

The settings page is a client component that renders the sources feature. It has no other logic.

Sources: [apps/web/src/modules/settings/settings-workspace.tsx:1-9](https://github.com/RadteamBaoDA/Umwelt-OS/blob/main/apps/web/src/modules/settings/settings-workspace.tsx#L1-L9)

## Summary

The provided files establish the high-level layout: backend domain modules in `modules/`, mirrored unit tests in `tests/unit/modules/`, and front-end feature modules in `apps/web/src/modules/`. To document installation, configuration, and running the application, the files listed in the original template (such as `README.md`, `package.json`, `docker-compose.dev.yml`, and `scripts/dev_workspace.py`) would need to be provided.