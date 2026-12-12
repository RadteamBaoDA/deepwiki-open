# Architecture

## Purpose and Scope

- [Architecture](architecture): Describes the modular architecture with feature modules exposing public entry points (index.ts for web, public.py for backend) and layered backend code (REST routes, service facades, ORM persistence, Pydantic DTOs), along with the system's HTTP contracts, data effects, and permissions.