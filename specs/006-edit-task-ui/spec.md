# Feature Specification: Edit Task Details UI

**Backlog ID**: BL-06  
**Feature Branch**: `006-edit-task-ui`  
**Created**: 2026-12-17  
**Status**: Clarified / Ready for implementation (in progress)

**Input**: Enable the task detail page form to edit fields using existing PUT API.

## User Scenarios & Testing

### User Story 1 - Edit and save a task (Priority: P1)

A team member opens a task, changes fields, and saves successfully.

**Acceptance Scenarios**:

1. **Given** a task detail page, **When** the page loads, **Then** form fields are editable (not disabled).
2. **Given** valid edits, **When** the user saves, **Then** changes persist via `PUT /api/tasks/{id}` and are visible after refresh.
3. **Given** a blank title, **When** save is attempted, **Then** a clear UI error is shown and nothing is persisted.

### User Story 2 - Change status freely (Priority: P1)

1. **Given** any current status, **When** the user selects any other allowed status and saves, **Then** the new status is stored.

### User Story 3 - Cancel / navigate away (Priority: P2)

1. **Given** unsaved edits, **When** the user returns to the board without saving, **Then** the previous values remain unchanged.

## Requirements

- **FR-001**: Detail form MUST allow editing title, description, assignee, priority, status.
- **FR-002**: Save MUST call existing `PUT /api/tasks/{id}` (no new write API).
- **FR-003**: Validation errors MUST be visible in the UI.
- **FR-004**: Assignee options MUST come from predefined team members.
- **FR-005**: No delete control in this feature.

## Clarifications

| Topic | Decision |
|---|---|
| Blank title | Reject with UI message |
| Status movement | Any → any |
| API | Reuse BL-05 PUT |
| Autosave | No — explicit Save |

## Success Criteria

- **SC-001**: User can complete an edit without using API docs.
- **SC-002**: Invalid title never persists.
- **SC-003**: Board reflects saved changes after navigation back.

## Assumptions

- BL-05 API is complete and trusted.
- Filter/search/export remain separate backlog items.
