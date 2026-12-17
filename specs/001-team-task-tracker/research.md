# Research: Team Task Tracker

**Date**: 2026-12-17

## Decisions

### 1. FastAPI + Jinja2 instead of a SPA

- **Decision**: Server-rendered HTML with light JavaScript.
- **Rationale**: Matches constitution simplicity; one process; easy workshop demo.
- **Alternatives considered**: React/Vite SPA — rejected as unnecessary complexity.

### 2. SQLAlchemy 2.x + SQLite

- **Decision**: Use SQLAlchemy ORM with a local SQLite file.
- **Rationale**: Simple persistence, easy seeding, good pytest isolation via
  temporary DB paths.
- **Alternatives considered**: Raw sqlite3 — workable but less structured for
  models/schemas; PostgreSQL — overkill for workshop.

### 3. REST resources for tasks + members

- **Decision**: `/api/tasks` CRUD-lite (no delete) and `/api/members` read-only.
- **Rationale**: Clear contracts for create/list/get/update/filter.
- **Alternatives considered**: GraphQL — unnecessary for this scope.

### 4. Seed-once on first initialization

- **Decision**: Insert sample members/tasks only when tables are empty at first
  create.
- **Rationale**: Matches clarified requirements; avoids duplicate seeds.

## Open Items Resolved by Clarification

All material UX/business questions were resolved in `spec.md` clarifications.
No unresolved technical blockers remain for implementation.
