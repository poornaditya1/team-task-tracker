# Feature Specification: Retrieve & Update Task API

**Backlog ID**: BL-05  
**Feature Branch**: `005-task-retrieve-update-api`  
**Created**: 2026-12-17  
**Status**: Completed

**Input**: Expose API to fetch one task and update its fields/status; support query filters on list.

## User Scenarios & Testing

### User Story 1 - Retrieve task details (Priority: P1)

1. **Given** a task id, **When** `GET /api/tasks/{id}` is called, **Then** full task fields are returned.
2. **Given** an unknown id, **When** retrieved, **Then** the API returns 404.

### User Story 2 - Update task fields (Priority: P1)

1. **Given** an existing task, **When** `PUT /api/tasks/{id}` sends valid fields, **Then** changes persist and `updated_at` changes.
2. **Given** blank title on update, **When** PUT is attempted, **Then** validation fails.
3. **Given** any allowed status value, **When** updating status, **Then** any-to-any transition is accepted.

### User Story 3 - Filter list via API (Priority: P2)

1. **Given** multiple tasks, **When** listing with status/assignee/priority query params, **Then** AND semantics apply.

## Requirements

- **FR-001**: System MUST provide `GET /api/tasks/{id}`.
- **FR-002**: System MUST provide `PUT /api/tasks/{id}` for title, description, assignee, priority, status.
- **FR-003**: Update MUST enforce the same validation rules as create.
- **FR-004**: List endpoint MUST accept optional combined filters.
- **FR-005**: UI edit form is explicitly out of scope (BL-06).

## Success Criteria

- **SC-001**: Get/update/filter covered by automated API tests.
- **SC-002**: Detail page can render API-backed data even if edit controls are disabled.

## Assumptions

- No delete endpoint in this release.
- Filter UI polish remains BL-07 / BL-08.
