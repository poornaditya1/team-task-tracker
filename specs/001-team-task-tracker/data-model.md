# Data Model: Team Task Tracker

## Enumerations

### Priority
- `low`
- `medium`
- `high`

### Status
- `todo`
- `in_progress`
- `in_review`
- `done`

Display labels: Low/Medium/High and To Do/In Progress/In Review/Done.

## Entities

### TeamMember

| Field | Type | Required | Notes |
|---|---|---|---|
| id | integer | yes | Primary key |
| name | string | yes | Unique display name used as assignee |

Seeded members (workshop defaults):
- Alex Rivera
- Jordan Lee
- Sam Patel
- Casey Nguyen

### Task

| Field | Type | Required | Notes |
|---|---|---|---|
| id | integer | yes | Primary key / unique identifier |
| title | string | yes | Non-blank after trim |
| description | string | no | Optional; may be empty |
| assignee | string | yes | Must match a TeamMember.name |
| priority | enum | yes | low / medium / high |
| status | enum | yes | todo / in_progress / in_review / done |
| created_at | datetime | yes | Set on create (UTC) |
| updated_at | datetime | yes | Updated on every change (UTC) |

## Validation Rules

1. Title must be non-empty after trimming whitespace.
2. Assignee must exist in TeamMember table.
3. Priority and status must be valid enum values.
4. Status transitions: any → any (no workflow restrictions in v1).
5. Delete is not supported.

## Filter Semantics

Filters are optional and combined with AND:
- `status`
- `assignee`
- `priority`

Unspecified dimensions do not constrain results.

## Seed Behavior

On first database initialization (empty tables):
1. Insert predefined team members.
2. Insert a small set of sample tasks spanning statuses and priorities.
Subsequent startups must not re-seed.
