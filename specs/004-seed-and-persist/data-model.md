# Data Model: Seed & Persist (BL-04)

### TeamMember
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| name | string | unique |

Seeded: Alex Rivera, Jordan Lee, Sam Patel, Casey Nguyen

### Task
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| title | string | required |
| description | text | optional |
| assignee | string | member name |
| priority | string | enum |
| status | string | enum |
| created_at | datetime | UTC |
| updated_at | datetime | UTC |

Four sample tasks span multiple statuses/priorities.
