# Research: Create Task (BL-03)

## Decision: Pydantic field validators for blank titles

Reject whitespace-only titles at schema boundary before persistence.

## Decision: Assignee membership check in service

TeamMember table is source of truth; unknown names return 422.
