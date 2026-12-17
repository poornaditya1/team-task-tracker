# Data Model: Create Task (BL-03)

Uses `Task` and `TeamMember`.

### Create payload rules

| Field | Rule |
|---|---|
| title | required, non-blank after trim |
| description | optional string |
| assignee | must match TeamMember.name |
| priority | enum low/medium/high |
| status | enum todo/in_progress/in_review/done |
| created_at / updated_at | server-generated |
