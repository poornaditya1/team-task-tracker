# Feature Specification: Seed Data & Persistence

**Backlog ID**: BL-04  
**Feature Branch**: `004-seed-and-persist`  
**Created**: 2026-12-17  
**Status**: Completed

**Input**: Persist tasks across restarts; seed sample members/tasks only on first DB init.

## User Scenarios & Testing

### User Story 1 - First-run sample data (Priority: P1)

1. **Given** a fresh database, **When** the app starts, **Then** predefined members and sample tasks exist.
2. **Given** data already exists, **When** the app restarts, **Then** seed data is not duplicated.

### User Story 2 - Persist across restart (Priority: P1)

1. **Given** a newly created task, **When** the app restarts, **Then** the task is still available.

## Requirements

- **FR-001**: System MUST store tasks in a local SQLite database.
- **FR-002**: System MUST seed team members and sample tasks only when tables are empty at init.
- **FR-003**: System MUST NOT re-seed on subsequent startups.
- **FR-004**: Database files MUST stay out of source control.

## Success Criteria

- **SC-001**: Seed-once automated test passes.
- **SC-002**: Manual restart retains created tasks.

## Assumptions

- Four workshop team members and four sample tasks are sufficient.
