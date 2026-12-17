# BL-04 — First-run seed data & persistence

| Field | Value |
|---|---|
| **ID** | BL-04 |
| **Status** | done |
| **Priority** | P1 |
| **Feature folder** | [`../004-seed-and-persist/`](../004-seed-and-persist/) |

## Story

As a facilitator/demo user, the app seeds sample members and tasks on first run
and keeps my changes after restart.

## Scope

- SQLite persistence
- Seed team members + sample tasks only when DB is empty
- Gitignore database files

## Out of scope

- Cloud databases
- Re-seeding on every start

## Acceptance (summary)

- [x] Fresh DB gets seed data once
- [x] Restart does not duplicate seed
- [x] Created tasks survive restart

## Spec Kit artifacts

Full set in `specs/004-seed-and-persist/`.
