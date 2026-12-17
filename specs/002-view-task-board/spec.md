# Feature Specification: View Task Board

**Backlog ID**: BL-02  
**Feature Branch**: `002-view-task-board`  
**Created**: 2026-12-17  
**Status**: Completed

**Input**: Provide a shared board listing tasks with title, assignee, priority, status.

## User Scenarios & Testing

### User Story 1 - See shared work (Priority: P1)

A team member opens the app and sees current tasks.

**Acceptance Scenarios**:

1. **Given** tasks exist, **When** opening `/`, **Then** each task shows title, assignee, priority, and status.
2. **Given** no tasks exist, **When** opening `/`, **Then** a clear empty state is shown.

### User Story 2 - Open task details (Priority: P2)

A team member can click a task to open its detail page (read view).

**Acceptance Scenarios**:

1. **Given** a listed task, **When** clicking its title, **Then** the detail page shows full fields.

## Requirements

- **FR-001**: System MUST list tasks on a board view.
- **FR-002**: System MUST show empty state when no tasks exist.
- **FR-003**: System MUST expose `GET /api/tasks` for listing.
- **FR-004**: Board rows MUST link to a detail route.

## Success Criteria

- **SC-001**: Seeded board is visible on first load.
- **SC-002**: List API covered by automated tests.

## Assumptions

- Editing on the detail page is out of scope here (see BL-06).
- Filtering UI is out of scope here (see BL-07).
