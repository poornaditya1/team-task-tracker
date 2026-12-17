# Feature Specification: Create Task

**Backlog ID**: BL-03  
**Feature Branch**: `003-create-task`  
**Created**: 2026-12-17  
**Status**: Completed

**Input**: Allow creating tasks with validated title, optional description, assignee, priority, status.

## User Scenarios & Testing

### User Story 1 - Create a valid task (Priority: P1)

**Acceptance Scenarios**:

1. **Given** the create form, **When** submitting a non-blank title and valid fields, **Then** the task is saved and appears on the board.
2. **Given** a blank title, **When** create is attempted, **Then** validation fails with a clear error.
3. **Given** an unknown assignee, **When** create is attempted, **Then** the request is rejected.

## Requirements

- **FR-001**: System MUST accept `POST /api/tasks` with title, optional description, assignee, priority, status.
- **FR-002**: Title MUST be non-blank after trim.
- **FR-003**: Assignee MUST be from predefined team members.
- **FR-004**: Priority MUST be low/medium/high; status MUST be todo/in_progress/in_review/done.
- **FR-005**: Board UI MUST provide a create form.

## Success Criteria

- **SC-001**: Valid create returns 201 and persists.
- **SC-002**: Blank title and unknown assignee fail in automated tests.

## Assumptions

- Delete is out of scope.
- Richer field-level UI error presentation may still improve later.
